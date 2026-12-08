# Palengke Online

A made-up online marketplace in the Philippines. It is sample data for the tests of the
`ph-dev-law` and `compliance-suggest` skills. It is not a real product and it cannot run.

What the app does:

- Buyers and sellers each make an account with their name, email, city and location.
- Sellers post goods for sale, with photos of the goods.
- Buyers write reviews of sellers and comments on listings.
- Buyers place online orders and pay for them by e-wallet.
- The developer takes a commission on every sale (5%).
- All users are 18 years old or older.

Stack: TypeScript, a React front end and an Express API. Source is in `src/`:

- `models.ts`: shared types and constants
- `server.ts`: the API (sign-up, listings, reviews, comments, orders)
- `SignUp.tsx`, `ListingPage.tsx`, `Checkout.tsx`: the three screens
