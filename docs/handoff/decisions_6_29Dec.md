# Decisions 6: one shared link through main

29 December 2026. Given by Peter after step 1.1. This replaces every mention of Vercel in older documents.

- **No Vercel for now.** Render serves both the screens and the backend, from one address.
- `main` on GitHub is the gateway to Render. Every change ends up on `main`, and Render then updates the link that Peter and Ben share.
- Each step is built on its own short branch. When its checks pass, it is merged into `main`. Peter has approved these merges in advance. Conflicts are settled according to Peter's specification and the newest decisions.
- Still needs Peter's yes: spending money, deleting data or a database, and real patient information.
- The new screens replace the first demo's screens now. Sign-in returns to the link in step 5.2. Until then it holds invented data only, and nothing typed there is shared or stored on the server.
