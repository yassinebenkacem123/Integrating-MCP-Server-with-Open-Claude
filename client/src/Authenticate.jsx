import { useEffect } from "react";
import { useStytch } from "@stytch/react";

function Authenticate() {
  const stytch = useStytch();

  useEffect(() => {
    const params = new URLSearchParams(window.location.search);
    const token = params.get("token");
    const type = params.get("stytch_token_type");

    if (token && type) {
      stytch.magicLinks.authenticate(token, { session_duration_minutes: 60 });
    }
  }, []);

  return (
    <div
      style={{
        display: "flex",
        justifyContent: "center",
        alignItems: "center",
        height: "100vh",
      }}
    >
      <h2>Authenticating...</h2>
    </div>
  );
}

export default Authenticate;