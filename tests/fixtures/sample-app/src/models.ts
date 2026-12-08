// Palengke Online: shared types and constants. Made-up sample app, not runnable.

export const PRIVACY_NOTICE_URL = "/privacy-notice";
export const PRIVACY_NOTICE_VERSION = "2026-01";

// Why this way: one constant feeds both the checkbox label and the stored record,
// so the record always holds the exact words the user saw.
export const CONSENT_TEXT =
  "I agree that Palengke Online may collect and use my name, email address, city, " +
  "location and e-wallet number to run my account, to show sellers' name, city and " +
  "location on their listings, to deliver and pay for my orders, and to pay sellers for " +
  "their sales.";

export const COMMISSION_RATE = 0.05;

export interface User {
  id: string;
  name: string;
  email: string;
  city: string;
  latitude?: number;
  longitude?: number;
  walletId?: string; // sellers only: the e-wallet that is paid for their sales
  consentAt: string; // ISO time the consent box was ticked
  noticeVersion: string; // PRIVACY_NOTICE_VERSION at that time
  consentText: string; // CONSENT_TEXT at that time
}

export interface Listing {
  id: string;
  sellerId: string;
  title: string;
  description: string;
  priceCentavos: number;
  photos: string[]; // file names under uploads/
}

export interface Review {
  id: string;
  sellerId: string;
  buyerId: string;
  rating: number; // 1 to 5
  text: string;
  createdAt: string;
}

export interface Comment {
  id: string;
  listingId: string;
  authorId: string;
  text: string;
  createdAt: string;
}

export interface Order {
  id: string;
  listingId: string;
  buyerId: string;
  sellerId: string;
  amountCentavos: number;
  commissionCentavos: number;
  ewalletPaymentId: string;
  paidAt: string;
}

// What GET /listings/:id sends to the listing page.
export interface ListingView {
  listing: Listing;
  seller: Pick<User, "id" | "name" | "city" | "latitude" | "longitude">;
  reviews: Review[];
  comments: Comment[];
}
