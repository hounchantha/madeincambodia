# cPanel Deployment Guide for Khmer Products Website

This guide will help you deploy your Flask application to cPanel hosting with Python support.

## Prerequisites
- cPanel hosting account with Python support
- Access to cPanel File Manager or FTP
- Python 3.7+ available on your hosting

## Step 1: Prepare Your Files

Ensure you have these files ready for upload:
- `passenger_wsgi.py` (WSGI entry point - already created)
- `.htaccess` (URL routing configuration - already created)
- `api_server.py` (main Flask application)
- `requirements.txt` (Python dependencies)
- `khmer_products.db` (SQLite database)
- `index.html`, `style.css`, `script.js`, `mobile-styles.css`
- All image folders (CBSLOGO, CamboChef, Cellcard, etc.)
- `made-in-cambodia-poster.jpg`

## Step 2: Upload Files to cPanel

1. **Login to cPanel** and open File Manager
2. **Navigate to public_html** (or your domain's document root)
3. **Upload all files** maintaining the folder structure:
   ```
   public_html/
   ├── passenger_wsgi.py
   ├── .htaccess
   ├── api_server.py
   ├── requirements.txt
   ├── khmer_products.db
   ├── index.html
   ├── style.css
   ├── script.js
   ├── mobile-styles.css
   ├── made-in-cambodia-poster.jpg
   ├── CBSLOGO/
   ├── CamboChef/
   ├── Cellcard/
   └── [all other folders]
   ```

## Step 3: Set Up Python Application in cPanel

1. **Find Python Apps** in cPanel (usually under "Software" section)
2. **Create New Application**:
   - **Python Version**: Select Python 3.7+ (highest available)
   - **Application Root**: `/public_html` (or your domain path)
   - **Application URL**: Leave blank for root domain
   - **Application Startup File**: `passenger_wsgi.py`
   - **Application Entry Point**: `application`

3. **Click "Create"**

## Step 4: Install Dependencies

1. **Open Terminal** in cPanel (or use the Python app's terminal)
2. **Navigate to your application directory**:
   ```bash
   cd /home/yourusername/public_html
   ```
3. **Install requirements**:
   ```bash
   pip install -r requirements.txt
   ```

## Step 5: Set File Permissions

1. **Set database permissions**:
   ```bash
   chmod 664 khmer_products.db
   ```
2. **Set directory permissions**:
   ```bash
   chmod 755 .
   chmod 644 *.py *.html *.css *.js
   ```

## Step 6: Configure Database Path (if needed)

If you encounter database connection issues, you may need to update the database path in `api_server.py`:

```python
# Change this line if needed:
DATABASE_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'khmer_products.db')

# To this (adjust path as needed):
DATABASE_PATH = '/home/yourusername/public_html/khmer_products.db'
```

## Step 7: Test Your Application

1. **Visit your domain** in a web browser
2. **Check API endpoints**:
   - `yourdomain.com/api/health` - Should return health status
   - `yourdomain.com/api/manufacturers` - Should return manufacturer data
   - `yourdomain.com/api/products` - Should return product data

## Step 8: Restart Application (if needed)

If you make changes:
1. **Go to Python Apps** in cPanel
2. **Click "Restart"** next to your application

## Troubleshooting

### Common Issues:

1. **500 Internal Server Error**:
   - Check error logs in cPanel
   - Verify file permissions
   - Ensure all dependencies are installed

2. **Database Connection Error**:
   - Check database file permissions (664)
   - Verify database path in `api_server.py`
   - Ensure SQLite is available on the server

3. **Static Files Not Loading**:
   - Check `.htaccess` file is uploaded
   - Verify file permissions (644 for files, 755 for directories)
   - Clear browser cache

4. **Python Module Not Found**:
   - Reinstall requirements: `pip install -r requirements.txt`
   - Check Python version compatibility

### Error Log Locations:
- cPanel Error Logs (usually in cPanel > Metrics > Errors)
- Application logs (check Python Apps section)

## Performance Optimization

1. **Enable caching** (already configured in .htaccess)
2. **Compress images** if needed
3. **Use CDN** for static assets (optional)
4. **Monitor resource usage** in cPanel

## Security Notes

- Database file has restricted permissions (664)
- Static file caching is enabled
- CORS is configured for API access
- File upload restrictions are in place

## Support

If you encounter issues:
1. Check cPanel error logs first
2. Verify all files are uploaded correctly
3. Ensure Python version compatibility
4. Contact your hosting provider for Python-specific support

---

**Note**: This configuration assumes your hosting provider supports Python applications through cPanel. If not available, you may need to convert to a static version or use a different hosting solution.