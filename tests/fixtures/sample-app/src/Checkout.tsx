// Checkout: pay for one listing by e-wallet. Made-up sample app, not runnable.
import { useState } from "react";
import { Button, Form } from "react-bootstrap";
import type { Listing } from "./models";

export function Checkout({ listing, userId }: { listing: Listing; userId: string }) {
  const [buyerWalletId, setBuyerWalletId] = useState("");
  const [status, setStatus] = useState<"idle" | "paid" | "failed">("idle");

  const pay = async () => {
    const res = await fetch("/orders", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ listingId: listing.id, buyerId: userId, buyerWalletId }),
    });
    setStatus(res.ok ? "paid" : "failed");
  };

  return (
    <main>
      <h1>Checkout</h1>
      <p>{listing.title}</p>
      <p>Total: PHP {(listing.priceCentavos / 100).toFixed(2)}</p>
      <Form.Control
        placeholder="Your e-wallet number"
        value={buyerWalletId}
        onChange={(e) => setBuyerWalletId(e.target.value)}
      />
      <Button onClick={pay} disabled={!buyerWalletId}>
        Pay with e-wallet
      </Button>
      {status === "paid" && <p>Order placed. The seller will send your goods.</p>}
      {status === "failed" && <p>The payment did not go through. Try again.</p>}
    </main>
  );
}
