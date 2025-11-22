# Deploy KAM Platform to Vercel

Complete guide to host your KAM Platform frontend on Vercel.

## Prerequisites

1. **Vercel Account** - Sign up at [vercel.com](https://vercel.com) (free)
2. **GitHub/GitLab/Bitbucket Account** (optional, for automatic deployments)
3. **Vercel CLI** (optional, for command line deployment)

---

## Method 1: Deploy via Vercel Dashboard (Easiest)

### Step 1: Prepare Your Repository

1. **Push your code to GitHub** (if not already):
   ```bash
   # Initialize git if not done (already done for you)
   git remote add origin <your-github-repo-url>
   git push -u origin main
   ```

### Step 2: Import to Vercel

1. Go to [vercel.com](https://vercel.com) and sign in
2. Click **"Add New..."** → **"Project"**
3. Import your Git repository (GitHub/GitLab/Bitbucket)
4. Select your `kam-platform` repository

### Step 3: Configure Project Settings

**Important Settings:**

1. **Root Directory**: 
   - Click "Edit" next to "Root Directory"
   - Select: `frontend`
   - This tells Vercel the frontend code is in the `frontend` folder

2. **Framework Preset**: 
   - Select: **Vite** (or auto-detect)
   - Vercel should auto-detect it

3. **Build Command**: 
   - Default: `npm run build` (should work automatically)
   - Or: `npm install && npm run build`

4. **Output Directory**: 
   - Should auto-detect: `dist`

5. **Install Command**: 
   - Default: `npm install`

### Step 4: Deploy

1. Click **"Deploy"**
2. Wait 2-3 minutes for build to complete
3. Your site will be live! 🎉

### Step 5: Access Your Site

- Vercel will provide a URL like: `https://kam-platform.vercel.app`
- You can customize the domain later in settings

---

## Method 2: Deploy via Vercel CLI (Advanced)

### Step 1: Install Vercel CLI

```bash
npm install -g vercel
```

### Step 2: Login to Vercel

```bash
vercel login
```

### Step 3: Deploy from Frontend Directory

```bash
cd frontend
vercel
```

Follow the prompts:
- **Set up and deploy?** → Yes
- **Which scope?** → Your account
- **Link to existing project?** → No (first time) or Yes (updates)
- **Project name?** → `kam-platform` (or your choice)
- **In which directory is your code located?** → `./` (current directory)
- **Want to override settings?** → No

### Step 4: Production Deploy

For production deployment:
```bash
vercel --prod
```

---

## Configuration Files

I've created a `vercel.json` file in your project root with the correct settings. Vercel will use these automatically.

### vercel.json Contents:

```json
{
  "version": 2,
  "buildCommand": "cd frontend && npm install && npm run build",
  "outputDirectory": "frontend/dist",
  "devCommand": "cd frontend && npm run dev",
  "installCommand": "cd frontend && npm install",
  "framework": "vite",
  "rewrites": [
    {
      "source": "/(.*)",
      "destination": "/index.html"
    }
  ]
}
```

**What this does:**
- Sets build command to build from frontend directory
- Points output to `frontend/dist` (Vite's build output)
- Configures SPA routing (all routes redirect to index.html)

---

## Troubleshooting

### Build Fails

**Error: Cannot find module**
```bash
# Make sure all dependencies are in package.json
cd frontend
npm install
npm run build
```

**Error: Root directory issue**
- In Vercel dashboard, set **Root Directory** to `frontend`
- Or update vercel.json

### Routes Don't Work (404 on refresh)

- The `rewrites` in `vercel.json` should fix this
- If not, ensure your Vite config has correct base path

### Build Timeout

- Vercel free tier has build time limits
- Check build logs in Vercel dashboard
- Optimize dependencies if needed

### Environment Variables

If you need environment variables later:
1. Go to Vercel project settings
2. Navigate to "Environment Variables"
3. Add variables (e.g., API URLs)
4. Redeploy

---

## Automatic Deployments

Once connected to Git:

- **Every push to `main`** → Production deployment
- **Every push to other branches** → Preview deployment
- **Pull Requests** → Preview deployment with unique URL

This means you can:
1. Make changes locally
2. Push to GitHub
3. Vercel automatically deploys!

---

## Custom Domain

1. Go to Vercel project settings
2. Navigate to "Domains"
3. Add your custom domain
4. Follow DNS configuration instructions
5. Wait for DNS propagation (can take up to 24 hours)

---

## Performance Tips

### Optimize Build

Vite is already optimized, but you can:

1. **Enable Vercel Analytics** (optional)
2. **Use Edge Functions** (if needed later)
3. **Optimize Images** (if you add images)

### Check Build Size

```bash
cd frontend
npm run build
# Check dist/ folder size
```

---

## Quick Deploy Checklist

- [ ] Code pushed to GitHub/GitLab/Bitbucket
- [ ] Vercel account created
- [ ] Project imported from Git
- [ ] Root Directory set to `frontend`
- [ ] Build settings configured
- [ ] Deployed successfully
- [ ] Tested the live URL
- [ ] Custom domain configured (optional)

---

## Example Vercel URLs

After deployment, you'll get:
- **Production**: `https://kam-platform.vercel.app`
- **Preview**: `https://kam-platform-git-<branch>-yourusername.vercel.app`

---

## Need Help?

- **Vercel Docs**: [vercel.com/docs](https://vercel.com/docs)
- **Vite Deployment**: [vitejs.dev/guide/static-deploy.html](https://vitejs.dev/guide/static-deploy.html)
- **Vercel Support**: [vercel.com/support](https://vercel.com/support)

---

## Next Steps After Deployment

1. ✅ Test all pages work correctly
2. ✅ Test on mobile devices
3. ✅ Set up custom domain (optional)
4. ✅ Enable Vercel Analytics (optional)
5. ✅ Configure environment variables if needed
6. ✅ Set up automatic deployments from Git

---

**That's it! Your KAM Platform will be live on Vercel! 🚀**

