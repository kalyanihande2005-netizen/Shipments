# Publish the Shipment Summary on GitHub Pages

1. Sign in to GitHub.
2. Create a new repository. Give it a name such as `shipment-summary` and set it to **Public**.
3. Upload these five files to the top level of the repository:
   - `index.html`
   - `shipment_summary.py`
   - `orders.csv`
   - `README.md`
   - `PUBLISHING.md`

   Do not place them inside another folder.
4. Open the repository's **Settings** tab.
5. In the left menu, open **Pages**.
6. Under **Build and deployment**, choose **Deploy from a branch**.
7. Under **Branch**, choose `main`.
8. For the folder, choose `/ (root)`.
9. Click **Save**.
10. Wait for GitHub Pages to publish the site. Open the link shown in the Pages section. It will usually look like `https://YOUR-USERNAME.github.io/REPOSITORY-NAME/`.

## Troubleshooting

### A file is missing

Check that all five files are at the top level of the repository, beside `index.html`. File names are case-sensitive on the published site. They must be exactly `shipment_summary.py` and `orders.csv`. If the page reports that a file cannot be found, correct the name or location and refresh the page.

### My changes do not appear yet

Wait a few minutes for GitHub Pages to deploy the latest commit. Refresh the page. If the old version still appears, try a hard refresh or open the link in a private/incognito window. Also check the repository's **Actions** tab for a Pages deployment that is still running or has failed.
