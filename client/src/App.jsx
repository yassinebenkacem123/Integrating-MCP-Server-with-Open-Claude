import { StytchLogin, IdentityProvider, useStytchUser, Products } from "@stytch/react";
import {Routes, Route} from 'react-router-dom';
import Authenticate from "./Authenticate";
function App() {
  const { user } = useStytchUser();

  const config = {
    products: [Products.emailMagicLinks],
    emailMagicLinksOptions: {
      loginRedirectURL: "http://localhost:5173/authenticate",
      signupRedirectURL: "http://localhost:5173/authenticate",
    },
    sessionOptions: {
      sessionDurationMinutes: 60,
    },
  };

  return (
    <Routes>
      <Route path="/" element={
        <div
          style={{
            display: "flex",
            justifyContent: "center",
            alignItems: "center",
            height: "100vh",
            width:"100vw",
          }}
        >
          {!user ? (
            <StytchLogin
              config={config}
            />
          ) : (
            <IdentityProvider />
          )}
        </div>
      } />
      <Route path="/authenticate" element={
        <Authenticate />
      }/>
    </Routes>
   
  );
}

export default App;