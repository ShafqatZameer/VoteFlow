# VoteFlow Admin Panel

## Admin Credentials
- **Username:** `Admin@99`
- **Password:** `Mubeen@88`

## Accessing the Admin Panel

1. **Login:** Visit http://127.0.0.1:8000/accounts/signin/ and login with the admin credentials
2. **Access Dashboard:** Click on "Admin Panel" button on the home page or visit http://127.0.0.1:8000/voting/admin/dashboard/

## Admin Panel Features

### 1. Dashboard
- View overview statistics:
  - Total election categories
  - Total candidates
  - Total votes cast
- Quick access to all admin features

### 2. Manage Candidates
**URL:** http://127.0.0.1:8000/voting/admin/candidates/

**Features:**
- **Add New Candidate:**
  - Select category (e.g., Presidential Election)
  - Enter candidate name
  - Enter party name (optional)
  - Upload photo (supports jpg, png, webp)
  - Add description (optional)
  - Set display order
  - Mark as active/inactive

- **View All Candidates:**
  - See complete list with photos
  - View candidate details (name, party, category, status)
  
- **Edit Candidate:**
  - Click "Edit" button next to any candidate
  - Update any candidate information
  - Replace photo if needed

- **Delete Candidate:**
  - Click "Delete" button next to any candidate
  - Confirm deletion

### 3. All Votes Cast
**URL:** http://127.0.0.1:8000/voting/admin/results/

**Features:**
- View complete list of all votes
- See who voted for which candidate
- View timestamp of each vote
- Filter by category
- Total vote count display

### 4. Vote Summary
**URL:** http://127.0.0.1:8000/voting/admin/vote-summary/

**Features:**
- See total votes per candidate
- View vote percentage for each candidate
- Visual progress bars showing vote distribution
- Candidates ranked by vote count
- Grouped by election category
- Print results option

## How to Use

### Adding a Candidate with Image

1. Go to **Manage Candidates**
2. Fill in the form:
   - **Category:** Select "Presidential Election"
   - **Name:** Enter candidate name (e.g., "Shehbaz Sharif")
   - **Party:** Enter party name (e.g., "PML-N")
   - **Photo:** Click "Choose File" and select an image
   - **Order:** Set display order (lower numbers appear first)
   - **Active:** Check to make candidate visible to voters
3. Click "Add Candidate"
4. Candidate will appear in the ballot immediately

### Viewing Results

1. **Individual Votes:**
   - Go to **All Votes Cast**
   - See every vote with voter name, candidate, and timestamp
   
2. **Summary Statistics:**
   - Go to **Vote Summary**
   - See total votes per candidate
   - View percentages and rankings
   - Use Print button to export results

## File Upload Guidelines

- **Supported formats:** JPG, PNG, WEBP, GIF
- **Recommended size:** 500x500 pixels or larger
- **File size:** Keep under 5MB for best performance
- **Photos are stored in:** `media/candidates/` directory

## Security Notes

- Only users with `is_staff=True` can access admin panel
- Admin user has superuser privileges
- Regular voters cannot access admin features
- All admin actions are logged

## Troubleshooting

### Images not showing:
- Ensure `MEDIA_URL` and `MEDIA_ROOT` are configured in settings.py
- Check that development server is serving media files
- Verify image was uploaded successfully to `media/candidates/`

### Cannot access admin panel:
- Verify you're logged in with admin credentials
- Check that user has `is_staff=True` permission
- Clear browser cache and try again

### Admin user not found:
Run the create_admin command again:
```bash
python manage.py create_admin
```

## Default Setup

The system comes pre-configured with:
- 1 Election Category: Presidential Election
- 2 Candidates: Imran Khan (PTI) and Nawaz Sharif (PML-N)
- Both candidates have photos already loaded

You can add more candidates or categories as needed through the admin panel.
