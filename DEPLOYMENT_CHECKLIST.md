# cPanel Deployment Checklist ✅

## Pre-Deployment Verification

### ✅ Files Created/Configured:
- [x] `passenger_wsgi.py` - WSGI entry point for cPanel
- [x] `.htaccess` - URL routing and static file configuration
- [x] `check_config.py` - Configuration verification script
- [x] `CPANEL_DEPLOYMENT_GUIDE.md` - Detailed deployment instructions
- [x] Database permissions fixed (664)

### ✅ Files to Upload to cPanel:

**Core Application Files:**
- [x] `passenger_wsgi.py`
- [x] `.htaccess`
- [x] `api_server.py`
- [x] `requirements.txt`
- [x] `khmer_products.db`

**Frontend Files:**
- [x] `index.html`
- [x] `style.css`
- [x] `script.js`
- [x] `mobile-styles.css`
- [x] `made-in-cambodia-poster.jpg`

**Image Directories:**
- [x] `CBSLOGO/` (9 files)
- [x] `CamboChef/` (7 files)
- [x] `Cellcard/` (3 files)
- [x] `KhmerBeverages/` (4 files)
- [x] `Kirisu/` (3 files)
- [x] `Manufacturers/` (9 files)
- [x] `Product/` (15 files)
- [x] `Saat/` (3 files)
- [x] `TelaKhmer/` (4 files)
- [x] `TubeCoffee/` (4 files)
- [x] `VET/` (3 files)
- [x] `WingBank/` (3 files)

## Deployment Steps

### Step 1: Upload Files
1. [ ] Login to cPanel File Manager
2. [ ] Navigate to `public_html` directory
3. [ ] Upload all files maintaining folder structure
4. [ ] Verify all image folders are uploaded correctly

### Step 2: Set Up Python Application
1. [ ] Go to "Python Apps" in cPanel
2. [ ] Create new application:
   - Python Version: 3.7+ (highest available)
   - Application Root: `/public_html`
   - Application URL: (leave blank for root)
   - Startup File: `passenger_wsgi.py`
   - Entry Point: `application`
3. [ ] Click "Create"

### Step 3: Install Dependencies
1. [ ] Open terminal in cPanel
2. [ ] Navigate to application directory
3. [ ] Run: `pip install -r requirements.txt`
4. [ ] Verify installation successful

### Step 4: Set Permissions
1. [ ] Database: `chmod 664 khmer_products.db`
2. [ ] Python files: `chmod 644 *.py`
3. [ ] Static files: `chmod 644 *.html *.css *.js`
4. [ ] Directories: `chmod 755 */`

### Step 5: Test Application
1. [ ] Visit your domain
2. [ ] Test API endpoints:
   - [ ] `/api/health` - Health check
   - [ ] `/api/manufacturers` - Manufacturer data
   - [ ] `/api/products` - Product data
3. [ ] Test frontend functionality:
   - [ ] Product search
   - [ ] Category filtering
   - [ ] Manufacturer filtering
   - [ ] Product modal
   - [ ] Mobile responsiveness

## Troubleshooting Checklist

### If you get 500 Internal Server Error:
- [ ] Check cPanel error logs
- [ ] Verify all files uploaded correctly
- [ ] Check file permissions
- [ ] Ensure Python dependencies installed
- [ ] Restart Python application

### If database doesn't work:
- [ ] Check database file permissions (664)
- [ ] Verify database path in `api_server.py`
- [ ] Test database connection manually

### If static files don't load:
- [ ] Check `.htaccess` file uploaded
- [ ] Verify file permissions
- [ ] Clear browser cache
- [ ] Check image folder structure

## Post-Deployment Verification

### Frontend Tests:
- [ ] Homepage loads correctly
- [ ] All CSS styles applied
- [ ] JavaScript functionality works
- [ ] Images display properly
- [ ] Mobile layout responsive

### API Tests:
- [ ] Health endpoint responds
- [ ] Manufacturers load in sidebar
- [ ] Products display in grid
- [ ] Search functionality works
- [ ] Filtering works correctly

### Performance Tests:
- [ ] Page load speed acceptable
- [ ] Images load quickly
- [ ] API responses fast
- [ ] Mobile performance good

## Configuration Summary

**WSGI Entry Point:** `passenger_wsgi.py`
**Main Application:** `api_server.py`
**Database:** `khmer_products.db` (SQLite)
**Dependencies:** Flask, Flask-CORS, Werkzeug, Gunicorn
**Static Files:** Handled by `.htaccess`
**Image Assets:** Multiple directories with logos and product images

## Support Resources

1. **Deployment Guide:** `CPANEL_DEPLOYMENT_GUIDE.md`
2. **Configuration Checker:** Run `python3 check_config.py`
3. **cPanel Documentation:** Check your hosting provider's Python app docs
4. **Error Logs:** Available in cPanel > Metrics > Errors

---

**Ready for Deployment! 🚀**

Your Flask application is now configured for cPanel hosting. Follow the checklist above for a smooth deployment process.