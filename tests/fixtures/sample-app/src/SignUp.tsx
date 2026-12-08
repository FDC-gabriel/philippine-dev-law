// Sign-up screen. Made-up sample app, not runnable.
import { useState, type FormEvent } from "react";
import { Button, Form } from "react-bootstrap";
import { CONSENT_TEXT, PRIVACY_NOTICE_URL } from "./models";

export function SignUp() {
  const [fields, setFields] = useState({ name: "", email: "", city: "", walletId: "" });
  const [coords, setCoords] = useState<{ latitude: number; longitude: number }>();
  const [consent, setConsent] = useState(false);

  const useMyLocation = () =>
    navigator.geolocation.getCurrentPosition(({ coords: c }) =>
      setCoords({ latitude: c.latitude, longitude: c.longitude }),
    );

  const submit = async (event: FormEvent) => {
    event.preventDefault();
    await fetch("/signup", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ ...fields, ...coords, consent }),
    });
  };

  const set = (key: keyof typeof fields) => (event: { target: { value: string } }) =>
    setFields({ ...fields, [key]: event.target.value });

  return (
    <Form onSubmit={submit}>
      <h1>Join Palengke Online</h1>
      <Form.Control placeholder="Name" value={fields.name} onChange={set("name")} required />
      <Form.Control placeholder="Email" type="email" value={fields.email} onChange={set("email")} required />
      <Form.Control placeholder="City" value={fields.city} onChange={set("city")} required />
      <Button variant="link" onClick={useMyLocation}>
        Use my location
      </Button>
      <Form.Control
        placeholder="E-wallet number (sellers only)"
        value={fields.walletId}
        onChange={set("walletId")}
      />

      <Form.Check
        type="checkbox"
        id="consent"
        label={CONSENT_TEXT}
        checked={consent}
        onChange={(event) => setConsent(event.target.checked)}
        required
      />
      <p>
        Read the <a href={PRIVACY_NOTICE_URL}>privacy notice</a> before you sign up.
      </p>

      <Button type="submit" disabled={!consent}>
        Create account
      </Button>
    </Form>
  );
}
