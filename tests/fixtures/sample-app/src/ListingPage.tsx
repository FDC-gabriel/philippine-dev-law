// Listing page: photos, the seller's location on a map, seller reviews and comments.
// Made-up sample app, not runnable.
import { useEffect, useState } from "react";
import { Button, Form } from "react-bootstrap";
import MapView, { Marker } from "react-map-gl/maplibre";
import "maplibre-gl/dist/maplibre-gl.css";
import type { ListingView } from "./models";

const MAP_STYLE = "https://demotiles.maplibre.org/style.json";

const post = (url: string, body: object) =>
  fetch(url, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

export function ListingPage({ id, userId }: { id: string; userId: string }) {
  const [view, setView] = useState<ListingView>();
  const [comment, setComment] = useState("");
  const [review, setReview] = useState("");
  const [rating, setRating] = useState(5);

  const load = () => fetch(`/listings/${id}`).then((r) => r.json()).then(setView);
  useEffect(() => {
    load();
  }, [id]);

  if (!view) return <p>Loading...</p>;
  const { listing, seller, reviews, comments } = view;

  const sendComment = async () => {
    await post(`/listings/${id}/comments`, { authorId: userId, text: comment });
    setComment("");
    load();
  };
  const sendReview = async () => {
    await post(`/sellers/${seller.id}/reviews`, { buyerId: userId, rating, text: review });
    setReview("");
    load();
  };

  return (
    <main>
      <h1>{listing.title}</h1>
      <p>PHP {(listing.priceCentavos / 100).toFixed(2)}</p>
      {listing.photos.map((photo) => (
        <img key={photo} src={`/uploads/${photo}`} alt={listing.title} width={240} />
      ))}
      <p>{listing.description}</p>

      <h2>
        Sold by {seller.name}, {seller.city}
      </h2>
      {seller.latitude !== undefined && seller.longitude !== undefined && (
        <MapView
          initialViewState={{ latitude: seller.latitude, longitude: seller.longitude, zoom: 12 }}
          mapStyle={MAP_STYLE}
          style={{ height: 200 }}
        >
          <Marker latitude={seller.latitude} longitude={seller.longitude} />
        </MapView>
      )}

      <h2>Reviews of this seller</h2>
      {reviews.map((r) => (
        <p key={r.id}>
          {r.rating}/5: {r.text}
        </p>
      ))}
      <Form.Select value={rating} onChange={(e) => setRating(Number(e.target.value))}>
        {[1, 2, 3, 4, 5].map((n) => (
          <option key={n}>{n}</option>
        ))}
      </Form.Select>
      <Form.Control placeholder="Write a review" value={review} onChange={(e) => setReview(e.target.value)} />
      <Button onClick={sendReview}>Post review</Button>

      <h2>Comments</h2>
      {comments.map((c) => (
        <p key={c.id}>{c.text}</p>
      ))}
      <Form.Control placeholder="Write a comment" value={comment} onChange={(e) => setComment(e.target.value)} />
      <Button onClick={sendComment}>Post comment</Button>
    </main>
  );
}
