# Perplexity API Proxy

This is a Flask backend server deployed on Render.
It acts as a secure bridge between a frontend website and the Perplexity AI API.

## How to use
1. Deploy this repo to Render.
2. Send POST requests to `https://YOUR-RENDER-URL.onrender.com/api/proxy`.
3. Include your API key in the header `X-Perplexity-Key`.
