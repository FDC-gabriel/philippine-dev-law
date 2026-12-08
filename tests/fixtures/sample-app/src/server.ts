// Palengke Online API. Made-up sample app, not runnable.
import { randomUUID } from "node:crypto";
import express from "express";
import multer from "multer";
import { Ewallet } from "@palengke/ewallet-sdk";
import {
  COMMISSION_RATE,
  CONSENT_TEXT,
  PRIVACY_NOTICE_VERSION,
  type Comment,
  type Listing,
  type Order,
  type Review,
  type User,
} from "./models";

// Stand-in for a real database.
const users = new Map<string, User>();
const listings = new Map<string, Listing>();
const orders = new Map<string, Order>();
const reviews: Review[] = [];
const comments: Comment[] = [];

const app = express();
const upload = multer({ dest: "uploads/" });
const ewallet = new Ewallet({ apiKey: process.env.EWALLET_API_KEY ?? "" });

app.use(express.json());

app.post("/signup", (req, res) => {
  const { name, email, city, latitude, longitude, walletId, consent } = req.body;
  if (!name || !email || !city) {
    return res.status(400).json({ error: "Name, email and city are required." });
  }
  if (consent !== true) {
    return res.status(400).json({ error: "Tick the consent box to sign up." });
  }

  const user: User = {
    id: randomUUID(),
    name,
    email,
    city,
    latitude,
    longitude,
    walletId,
    consentAt: new Date().toISOString(),
    noticeVersion: PRIVACY_NOTICE_VERSION,
    consentText: CONSENT_TEXT,
  };
  users.set(user.id, user);
  res.status(201).json({ id: user.id });
});

app.post("/listings", upload.array("photos", 5), (req, res) => {
  const { sellerId, title, description } = req.body;
  const priceCentavos = Number(req.body.priceCentavos);
  if (!users.has(sellerId)) return res.status(404).json({ error: "Seller not found." });
  if (!Number.isInteger(priceCentavos) || priceCentavos <= 0) {
    return res.status(400).json({ error: "Price must be a positive whole number of centavos." });
  }

  const listing: Listing = {
    id: randomUUID(),
    sellerId,
    title,
    description,
    priceCentavos,
    photos: (req.files as Express.Multer.File[]).map((file) => file.filename),
  };
  listings.set(listing.id, listing);
  res.status(201).json(listing);
});

app.get("/listings/:id", (req, res) => {
  const listing = listings.get(req.params.id);
  const seller = listing && users.get(listing.sellerId);
  if (!listing || !seller) return res.status(404).json({ error: "Listing not found." });

  res.json({
    listing,
    seller: {
      id: seller.id,
      name: seller.name,
      city: seller.city,
      latitude: seller.latitude,
      longitude: seller.longitude,
    },
    reviews: reviews.filter((review) => review.sellerId === seller.id),
    comments: comments.filter((comment) => comment.listingId === listing.id),
  });
});

app.post("/sellers/:sellerId/reviews", (req, res) => {
  const { buyerId, text } = req.body;
  const rating = Number(req.body.rating);
  if (!users.has(req.params.sellerId)) return res.status(404).json({ error: "Seller not found." });
  if (!(rating >= 1 && rating <= 5)) return res.status(400).json({ error: "Rating is 1 to 5." });

  const review: Review = {
    id: randomUUID(),
    sellerId: req.params.sellerId,
    buyerId,
    rating,
    text,
    createdAt: new Date().toISOString(),
  };
  reviews.push(review);
  res.status(201).json(review);
});

app.post("/listings/:id/comments", (req, res) => {
  const { authorId, text } = req.body;
  if (!listings.has(req.params.id)) return res.status(404).json({ error: "Listing not found." });

  const comment: Comment = {
    id: randomUUID(),
    listingId: req.params.id,
    authorId,
    text,
    createdAt: new Date().toISOString(),
  };
  comments.push(comment);
  res.status(201).json(comment);
});

app.post("/orders", async (req, res) => {
  const { listingId, buyerId, buyerWalletId } = req.body;
  const listing = listings.get(listingId);
  const seller = listing && users.get(listing.sellerId);
  if (!listing || !seller?.walletId) return res.status(404).json({ error: "Listing not found." });

  // Why this way: the amount comes from the stored listing, never from the request.
  const amountCentavos = listing.priceCentavos;
  const commissionCentavos = Math.round(amountCentavos * COMMISSION_RATE);

  try {
    const payment = await ewallet.charge({
      buyerWalletId,
      payeeWalletId: seller.walletId,
      amountCentavos,
      platformFeeCentavos: commissionCentavos,
    });
    const order: Order = {
      id: randomUUID(),
      listingId,
      buyerId,
      sellerId: seller.id,
      amountCentavos,
      commissionCentavos,
      ewalletPaymentId: payment.id,
      paidAt: new Date().toISOString(),
    };
    orders.set(order.id, order);
    res.status(201).json(order);
  } catch {
    res.status(502).json({ error: "The e-wallet payment did not go through." });
  }
});

app.listen(3000);
