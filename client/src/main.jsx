import { StrictMode } from 'react'
import { createRoot } from 'react-dom/client'
import './index.css'
import App from './App.jsx'
import { StytchProvider } from '@stytch/react';
import { StytchClient } from '@stytch/react';
import {BrowserRouter} from 'react-router-dom';
const stytch = new StytchClient(
  "public-token-test-d5ffd008-65c8-4361-8fa5-d97baf76e20c"
);
createRoot(document.getElementById('root')).render(
  <StytchProvider stytch={stytch}>
    <StrictMode>
      <BrowserRouter>
        <App />
      </BrowserRouter>
    </StrictMode>
  </StytchProvider>
,
)
