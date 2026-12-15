# Collection HQ

React + Vite dashboard for Rilla’s Pokéverse.

## Run

Use Node 22 or newer. Run `npm ci`, then `npm run dev`. Run `npm run build` for production; it validates both data files before building. Vercel detects Vite, builds with `npm run build` and serves `dist`.

## Collection maintenance

The JSON files in `data/` remain the source of truth. The dashboard reads them during each build. A GitHub update triggers a rebuild once the repository is connected to Vercel. The dashboard itself does not write collection data or store GitHub credentials. Continue confirmed collection updates through the connected ChatGPT review conversation.

The Collection status filter defaults to active records: Keep, Review and Verify current. This is not a confirmed ownership count. Transferred and Evolved records remain available through the status filter. Evolution snapshots remain separate.

Battle room uses saved role keywords. Showcases uses size flags and saved Showcase notes. Evolution and investment views use saved notes and roles. These filters do not calculate PvP ranks, Showcase scores, upgrade costs or live event availability. IV percentage is calculated from appraisal IVs; estimates remain estimates. Species initials are decorative identifiers, not Pokémon artwork.

## Deployment privacy

A private GitHub repository does not automatically make a Vercel deployment private. This static build contains the collection records in its assets. Enable deployment protection before sharing or using a hosted deployment if the collection must remain private. No deployment was created as part of this dashboard source change.

## Later work

Add validated record update helpers, family lookup, automated build checks, confirmed event feeds, and battle calculations. Event alerts are visibly marked as planned.
