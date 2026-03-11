# Gold Tier Troubleshooting Guide

**Version**: 1.0
**Last Updated**: 2026-03-11

---

## Quick Diagnostics

### System Health Check

Run this command to check overall system status:
```bash
python orchestrator_gold.py --status
```

Expected output shows all components green (🟢). Red (🔴) indicates issues.

### Log Locations

All logs are in `~/AI_Employee_Vault/Logs/`:
- `orchestrator_gold.log` - Orchestrator activity
- `accounting_watcher.log` - Accounting watcher
- `facebook_watcher.log` - Facebook watcher
- `instagram_watcher.log` - Instagram watcher
- `weekly_audit.log` - Business Intelligence runs

---

## Odoo Issues

### Issue: Cannot access Odoo at http://localhost:8069

**Symptoms**: Browser shows "Connection refused" or "Unable to connect"

**Diagnosis**:
```bash
# Check if Odoo containers are running
docker-compose ps

# Check Odoo logs
docker-compose logs odoo
```

**Solutions**:

1. **Containers not running**:
   ```bash
   cd ~/odoo_project
   docker-compose up -d
   ```

2. **Port conflict**:
   ```bash
   # Check what's using port 8069
   sudo lsof -i :8069

   # If something else is using it, either:
   # - Stop that service, OR
   # - Change Odoo port in docker-compose.yml
   ```

3. **Docker daemon not running**:
   ```bash
   sudo systemctl start docker
   sudo systemctl enable docker
   ```

---

### Issue: "Authentication failed" when using Odoo MCP

**Symptoms**: MCP tools return authentication errors

**Diagnosis**:
```bash
# Test authentication manually
python ~/test_odoo_api.py
```

**Solutions**:

1. **Wrong credentials in .env.gold**:
   ```bash
   # Verify credentials
   cat ~/AI_Employee_Vault/.env.gold | grep ODOO

   # Update if incorrect
   nano ~/AI_Employee_Vault/.env.gold
   ```

2. **API user doesn't exist or has wrong permissions**:
   - Login to Odoo web UI as admin
   - Go to Settings > Users & Companies > Users
   - Verify `ai_employee_api` user exists
   - Check user has Accounting and Invoicing permissions
   - Reset password if needed

3. **Database name mismatch**:
   - Verify `ODOO_DB` in .env.gold matches actual database name
   - Check database list in Odoo web UI

---

### Issue: Invoice creation fails

**Symptoms**: "Error creating invoice" in logs

**Diagnosis**:
```bash
# Check Odoo logs for specific error
docker-compose logs odoo | tail -50
```

**Solutions**:

1. **Missing customer/partner**:
   - Customer will be auto-created if doesn't exist
   - Check partner creation permissions for API user

2. **Missing product/service**:
   - Create at least one service product in Odoo
   - Go to Accounting > Customers > Products
   - Create service with income account assigned

3. **Invalid account configuration**:
   - Verify Chart of Accounts is configured
   - Check income accounts exist
   - Ensure fiscal year is set

---

### Issue: Odoo backup fails

**Symptoms**: Backup script errors or empty backup files

**Diagnosis**:
```bash
# Run backup manually
~/AI_Employee_Vault/scripts/backup_odoo.sh

# Check backup file
ls -lh ~/odoo_backups/
```

**Solutions**:

1. **Container name mismatch**:
   ```bash
   # Find actual container name
   docker ps | grep postgres

   # Update backup script with correct name
   nano ~/AI_Employee_Vault/scripts/backup_odoo.sh
   ```

2. **Insufficient permissions**:
   ```bash
   # Ensure backup directory is writable
   chmod 755 ~/odoo_backups
   ```

3. **Database connection issues**:
   ```bash
   # Test database connection
   docker exec odoo_project_db_1 psql -U odoo -d ai_employee_accounting -c "SELECT 1"
   ```

---

## Social Media Issues

### Issue: "Invalid access token" for Facebook/Instagram

**Symptoms**: Social media MCP tools return token errors

**Diagnosis**:
```bash
# Check token in .env.gold
cat ~/AI_Employee_Vault/.env.gold | grep FACEBOOK

# Test token validity (use Graph API Explorer)
```

**Solutions**:

1. **Token expired** (tokens last 60 days):
   - Go to Facebook Developers
   - Generate new long-lived token
   - Update .env.gold with new token
   - Restart social media watcher

2. **Insufficient permissions**:
   - Verify token has all required permissions:
     - pages_show_list
     - pages_read_engagement
     - pages_manage_posts
     - pages_manage_metadata
     - instagram_basic
     - instagram_manage_comments
     - instagram_manage_messages
   - Regenerate token with correct permissions

3. **Wrong page/account ID**:
   - Verify FACEBOOK_PAGE_ID is correct
   - Verify INSTAGRAM_ACCOUNT_ID is correct
   - Use Graph API Explorer to find correct IDs

---

### Issue: Posts not publishing to Facebook/Instagram

**Symptoms**: Post draft created but publish fails

**Diagnosis**:
```bash
# Check social media watcher logs
tail -50 ~/AI_Employee_Vault/Logs/facebook_watcher.log
tail -50 ~/AI_Employee_Vault/Logs/instagram_watcher.log
```

**Solutions**:

1. **Rate limit exceeded**:
   - Facebook: 200 calls/hour limit
   - Wait for rate limit to reset
   - Reduce posting frequency

2. **Content policy violation**:
   - Review content for policy violations
   - Check for prohibited content
   - Modify content and retry

3. **Image format/size issues**:
   - Facebook: Max 8MB, JPG/PNG
   - Instagram: Max 8MB, JPG/PNG, 1080x1080 recommended
   - Resize/convert images if needed

4. **Instagram requires images**:
   - Instagram posts MUST have at least one image
   - Add image to post before publishing

---

### Issue: Engagement metrics not updating

**Symptoms**: Metrics show zero or outdated data

**Diagnosis**:
```bash
# Test metrics fetch manually
python -c "from social_client import SocialMediaClient; client = SocialMediaClient(); print(client.get_engagement_metrics('POST_ID'))"
```

**Solutions**:

1. **Metrics not yet available**:
   - Wait 15-30 minutes after posting
   - Metrics update with delay

2. **Wrong post ID**:
   - Verify using correct platform-specific post ID
   - Check post exists and is published (not draft)

3. **Insights permission missing**:
   - Verify token has insights permissions
   - Regenerate token with correct permissions

---

## Calendar Integration Issues

### Issue: "Authentication failed" for Google Calendar

**Symptoms**: Calendar MCP tools return auth errors

**Diagnosis**:
```bash
# Check if token file exists
ls -la ~/AI_Employee_Vault/.google_token.pickle

# Check credentials file
ls -la ~/AI_Employee_Vault/.google_credentials.json
```

**Solutions**:

1. **Token expired or invalid**:
   ```bash
   # Delete token and re-authenticate
   rm ~/AI_Employee_Vault/.google_token.pickle

   # Run calendar client to re-auth
   cd ~/AI_Employee_Vault/mcp_servers/browser_mcp
   python calendar_client.py
   # Browser will open for authorization
   ```

2. **Credentials file missing**:
   - Download credentials.json from Google Cloud Console
   - Save to ~/AI_Employee_Vault/.google_credentials.json
   - Ensure file permissions: chmod 600

3. **API not enabled**:
   - Go to Google Cloud Console
   - Enable Google Calendar API for your project
   - Wait a few minutes for activation

---

### Issue: Calendar events not showing

**Symptoms**: get_upcoming_events returns empty list

**Diagnosis**:
```bash
# Test calendar access
python -c "from calendar_client import CalendarClient; client = CalendarClient(); client.authenticate(); print(client.get_upcoming_events())"
```

**Solutions**:

1. **Wrong calendar**:
   - Verify querying primary calendar
   - Check calendar ID in code

2. **Date range issue**:
   - Verify date range includes events
   - Check time zone settings

3. **No events in range**:
   - Add test event to calendar
   - Verify event appears in Google Calendar web UI

---

## Business Intelligence Issues

### Issue: Weekly audit fails to run

**Symptoms**: No briefing generated, errors in logs

**Diagnosis**:
```bash
# Run audit manually
python ~/AI_Employee_Vault/business_intelligence/weekly_audit.py --vault-path ~/AI_Employee_Vault

# Check logs
tail -100 ~/AI_Employee_Vault/Logs/weekly_audit.log
```

**Solutions**:

1. **Missing dependencies**:
   ```bash
   cd ~/AI_Employee_Vault/business_intelligence
   pip install -r requirements.txt  # If exists
   ```

2. **Data collection fails**:
   - Verify all MCP servers are running
   - Check Odoo is accessible
   - Test each data source individually

3. **Analysis errors**:
   - Check Business_Goals.md exists and is valid
   - Verify KPIs.md format is correct
   - Review analyzer.py logs for specific errors

---

### Issue: CEO briefing has no data

**Symptoms**: Briefing generated but shows zeros for all metrics

**Diagnosis**:
```bash
# Check data cache
ls -la ~/AI_Employee_Vault/Business_Intelligence/data_cache/

# Review latest dataset
cat ~/AI_Employee_Vault/Business_Intelligence/data_cache/dataset_*.json | jq
```

**Solutions**:

1. **No financial data**:
   - Create test invoices and expenses in Odoo
   - Wait for data to sync
   - Run audit again

2. **No social media data**:
   - Publish test posts to Facebook/Instagram
   - Wait for engagement metrics to update
   - Run audit again

3. **Data collector not querying correctly**:
   - Test each collector method individually
   - Check MCP server connections
   - Verify API credentials

---

## Watcher Issues

### Issue: Watcher process crashes repeatedly

**Symptoms**: Orchestrator shows watcher restarting frequently

**Diagnosis**:
```bash
# Check watcher logs
tail -100 ~/AI_Employee_Vault/Logs/[watcher_name]_watcher.log

# Check orchestrator logs
tail -100 ~/AI_Employee_Vault/Logs/orchestrator_gold.log
```

**Solutions**:

1. **Unhandled exception**:
   - Review stack trace in logs
   - Fix code issue or report bug
   - Restart watcher after fix

2. **Resource exhaustion**:
   ```bash
   # Check system resources
   top
   df -h
   free -h
   ```
   - Free up disk space if needed
   - Increase memory if needed
   - Reduce watcher check frequency

3. **API rate limits**:
   - Reduce API call frequency
   - Implement exponential backoff
   - Cache API responses

---

### Issue: Approval workflow not working

**Symptoms**: Items in /Pending_Approval/ not being processed

**Diagnosis**:
```bash
# Check folder structure
ls -la ~/AI_Employee_Vault/Pending_Approval/
ls -la ~/AI_Employee_Vault/Approved/

# Check watcher is running
ps aux | grep watcher
```

**Solutions**:

1. **Folders don't exist**:
   ```bash
   mkdir -p ~/AI_Employee_Vault/Pending_Approval
   mkdir -p ~/AI_Employee_Vault/Approved
   chmod 755 ~/AI_Employee_Vault/Pending_Approval
   chmod 755 ~/AI_Employee_Vault/Approved
   ```

2. **Watcher not monitoring folders**:
   - Restart accounting watcher
   - Check watcher configuration
   - Verify folder paths in code

3. **File format issues**:
   - Verify approval files are valid markdown
   - Check metadata JSON is valid
   - Review file naming convention

---

## MCP Server Issues

### Issue: MCP server not responding

**Symptoms**: Claude Code can't connect to MCP server

**Diagnosis**:
```bash
# Test MCP server directly
cd ~/AI_Employee_Vault/mcp_servers/[server_name]
python server.py
# Should start without errors
```

**Solutions**:

1. **Server not registered**:
   - Check ~/.config/claude-code/mcp_settings.json
   - Verify server entry exists
   - Verify paths are correct (absolute paths)

2. **Python path issues**:
   ```bash
   # Verify Python can find modules
   python -c "import sys; print(sys.path)"

   # Add PYTHONPATH to MCP settings if needed
   ```

3. **Dependencies missing**:
   ```bash
   cd ~/AI_Employee_Vault/mcp_servers/[server_name]
   pip install -r requirements.txt
   ```

---

## Performance Issues

### Issue: System running slowly

**Symptoms**: High CPU/memory usage, slow responses

**Diagnosis**:
```bash
# Check resource usage
top
htop  # If installed

# Check disk I/O
iostat

# Check disk space
df -h
```

**Solutions**:

1. **Too many watchers running**:
   - Stop non-essential watchers
   - Increase check intervals
   - Optimize watcher code

2. **Database performance**:
   ```bash
   # Optimize Odoo database
   docker exec odoo_project_db_1 vacuumdb -U odoo -d ai_employee_accounting -z
   ```

3. **Log files too large**:
   ```bash
   # Implement log rotation
   # Add to /etc/logrotate.d/ai_employee
   ```

---

## Network Issues

### Issue: Cannot connect to external APIs

**Symptoms**: API calls timeout or fail

**Diagnosis**:
```bash
# Test internet connectivity
ping google.com

# Test specific API endpoints
curl https://graph.facebook.com/v3.1/me
curl https://www.googleapis.com/calendar/v3/users/me/calendarList
```

**Solutions**:

1. **Firewall blocking**:
   - Check firewall rules
   - Allow outbound HTTPS (port 443)
   - Whitelist API domains

2. **Proxy configuration**:
   - Configure proxy in environment variables
   - Update MCP server configurations
   - Test with proxy settings

3. **DNS issues**:
   ```bash
   # Test DNS resolution
   nslookup graph.facebook.com
   nslookup www.googleapis.com

   # Try alternative DNS (8.8.8.8)
   ```

---

## Data Issues

### Issue: Data loss or corruption

**Symptoms**: Missing transactions, incorrect data

**Diagnosis**:
```bash
# Check Odoo database integrity
docker exec odoo_project_db_1 psql -U odoo -d ai_employee_accounting -c "SELECT COUNT(*) FROM account_move"

# Check recent backups
ls -lht ~/odoo_backups/ | head -10
```

**Solutions**:

1. **Restore from backup**:
   ```bash
   # Stop Odoo
   cd ~/odoo_project
   docker-compose down

   # Restore database
   gunzip -c ~/odoo_backups/odoo_backup_YYYY-MM-DD.sql.gz | docker exec -i odoo_project_db_1 psql -U odoo -d ai_employee_accounting

   # Start Odoo
   docker-compose up -d
   ```

2. **Prevent future data loss**:
   - Verify backups run daily
   - Test backup restoration monthly
   - Implement transaction logging
   - Use version control for configurations

---

## Emergency Procedures

### Complete System Reset

If system is completely broken and you need to start fresh:

```bash
# 1. Stop all services
python orchestrator_gold.py --stop  # If available
pkill -f watcher
pkill -f orchestrator

# 2. Stop Odoo
cd ~/odoo_project
docker-compose down

# 3. Restore from backup
cd ~
tar -xzf vault_silver_backup.tar.gz
# OR
tar -xzf vault_gold_complete.tar.gz

# 4. Restore Odoo database
gunzip -c ~/odoo_backups/odoo_backup_LATEST.sql.gz | docker exec -i odoo_project_db_1 psql -U odoo -d ai_employee_accounting

# 5. Restart services
cd ~/odoo_project
docker-compose up -d

cd ~/AI_Employee_Vault
python orchestrator_gold.py
```

---

## Getting Help

### Before Asking for Help

Collect this information:

1. **System Information**:
   ```bash
   uname -a
   python --version
   docker --version
   ```

2. **Error Logs**:
   ```bash
   # Last 100 lines of relevant logs
   tail -100 ~/AI_Employee_Vault/Logs/[relevant_log].log
   ```

3. **Configuration**:
   - Sanitized .env.gold (remove actual credentials)
   - MCP settings
   - Docker compose configuration

4. **Steps to Reproduce**:
   - What you were trying to do
   - What you expected to happen
   - What actually happened

### Support Resources

- **Documentation**: Check Skills/ folder for detailed guides
- **Logs**: Always check logs first
- **GitHub Issues**: Report bugs with full context
- **Community**: Share solutions with other users

---

## Preventive Maintenance

### Daily
- Monitor orchestrator status
- Check for errors in logs
- Verify backups completed

### Weekly
- Review CEO briefing for anomalies
- Check disk space usage
- Verify all watchers healthy

### Monthly
- Test backup restoration
- Review and rotate logs
- Update dependencies
- Security audit

### Quarterly
- Review and update business goals
- Optimize database performance
- Update API tokens
- System performance review

---

**Last Updated**: 2026-03-11
**Version**: 1.0
**Maintainer**: Gold Tier Implementation Team
