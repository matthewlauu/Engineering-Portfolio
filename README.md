# Matthew Lau — Mechanical Engineering Portfolio

Static portfolio for GitHub Pages. The homepage, About page, and four project pages are ready to serve. All pages and media files are in the repository root.

## Publish
Create a GitHub repository and push the contents of this folder to `main`, including `.nojekyll`. In **Settings → Pages**, choose **Deploy from a branch**, then **main** and **/(root)**. GitHub displays the URL after deploying.

## Preview and edit
Run `python3 -m http.server 8000` from this folder and open `http://localhost:8000/`. No dependencies are needed.

- Edit project copy, order, and media paths in `projects.json`.
- Add media files beside index.html. To add a project, copy an existing JSON entry and give it a unique slug.
- Edit homepage and About copy in `build.py` and styles in `style.css`.
- Run `python3 build.py` after changing content and commit the generated HTML alongside the source.
