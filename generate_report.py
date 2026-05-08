"""Generate VSMfiles Project Report in Word format."""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
import os

doc = Document()

# --- Styles ---
style = doc.styles['Normal']
style.font.name = 'Times New Roman'
style.font.size = Pt(12)
style.paragraph_format.line_spacing = 1.5

for i in range(1, 4):
    hs = doc.styles[f'Heading {i}']
    hs.font.name = 'Times New Roman'
    hs.font.bold = True
    hs.font.color.rgb = RGBColor(0, 0, 0)
    hs.font.size = Pt(16 - (i - 1) * 2)

def add_title_page():
    for _ in range(4):
        doc.add_paragraph()
    t = doc.add_paragraph()
    t.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = t.add_run('VSMfiles – Cloud File Storage System')
    r.bold = True
    r.font.size = Pt(24)
    r.font.name = 'Times New Roman'

    sub = doc.add_paragraph()
    sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = sub.add_run('Project Report')
    r2.font.size = Pt(18)
    r2.font.name = 'Times New Roman'

    for _ in range(3):
        doc.add_paragraph()
    info = [
        'Submitted by: [Your Name]',
        'Roll No: [Your Roll No]',
        'Branch: [Your Branch]',
        'Semester: [Your Semester]',
        'Guide: [Guide Name]',
        'College: [College Name]',
        'Academic Year: 2025-2026',
    ]
    for line in info:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run(line).font.size = Pt(14)
    doc.add_page_break()

def add_toc():
    doc.add_heading('Table of Contents', level=1)
    toc = [
        ('1', 'Introduction', ''),
        ('1.1', 'Objective of the Project', ''),
        ('1.2', 'Problem Definition', ''),
        ('1.3', 'Scope of the Project', ''),
        ('2', 'Theoretical Background', ''),
        ('2.1', 'Overview of Data Structures Used', ''),
        ('2.2', 'Concept and Working of Algorithm', ''),
        ('2.3', 'Algorithm Steps', ''),
        ('2.4', 'Example Illustration', ''),
        ('3', 'System Design / Implementation Scheme', ''),
        ('3.1', 'Flowchart', ''),
        ('3.2', 'System Architecture', ''),
        ('3.3', 'Pseudocode', ''),
        ('4', 'Implementation Details', ''),
        ('4.1', 'Language / Tools Used', ''),
        ('4.2', 'Execution Steps', ''),
        ('4.3', 'Source Code', ''),
        ('4.4', 'Sample Input / Output', ''),
        ('5', 'Result and Discussion', ''),
        ('5.1', 'Output Analysis', ''),
        ('5.2', 'Observations', ''),
        ('6', 'Applications', ''),
        ('7', 'Advantages and Limitations', ''),
        ('8', 'Conclusion', ''),
        ('9', 'References', ''),
    ]
    for num, title, _ in toc:
        p = doc.add_paragraph()
        indent = 0.5 if '.' in num else 0
        p.paragraph_format.left_indent = Inches(indent)
        p.add_run(f'{num}  {title}')
    doc.add_page_break()

def ch1():
    doc.add_heading('1. Introduction', level=1)
    doc.add_paragraph(
        'VSMfiles is a production-ready, secure cloud file storage system built with the Django web framework '
        'and Firebase Cloud Storage. It provides users with a modern, intuitive platform to upload, manage, '
        'organize, share, and download files securely from anywhere. The system features a glassmorphic dark-mode '
        'UI, hierarchical folder management, file versioning, collaborative sharing, and storage analytics.'
    )
    doc.add_heading('1.1 Objective of the Project', level=2)
    objs = [
        'To develop a secure cloud-based file storage and management system.',
        'To implement user authentication with session management and OAuth support.',
        'To integrate Firebase Cloud Storage for reliable and scalable file hosting.',
        'To provide hierarchical folder organization with breadcrumb navigation.',
        'To enable file versioning so users can track and restore previous versions.',
        'To implement collaborative file sharing with permission controls (view/edit).',
        'To build a modern, responsive UI with glassmorphism design and dark mode.',
        'To provide storage analytics and usage tracking for each user.',
        'To implement soft-delete (trash) functionality with restore capability.',
        'To deploy the application on cloud platforms (Render) for production use.',
    ]
    for o in objs:
        doc.add_paragraph(o, style='List Bullet')

    doc.add_heading('1.2 Problem Definition', level=2)
    doc.add_paragraph(
        'In today\'s digital world, individuals and organizations need reliable, secure, and accessible '
        'file storage solutions. Traditional local storage is prone to hardware failures, lacks accessibility '
        'from multiple devices, and offers no built-in sharing or collaboration features. Existing cloud '
        'solutions like Google Drive and Dropbox are feature-rich but expensive for organizations and lack '
        'customizability. There is a need for a lightweight, customizable, self-hosted cloud storage solution '
        'that provides essential features like secure uploads, sharing, versioning, and analytics while '
        'remaining cost-effective and easy to deploy.'
    )

    doc.add_heading('1.3 Scope of the Project', level=2)
    scopes = [
        'User registration, login, and logout with Django authentication and django-allauth (Google/GitHub OAuth).',
        'File upload to Firebase Cloud Storage with automatic local fallback.',
        'Hierarchical folder creation, navigation, and deletion.',
        'File operations: upload, download (signed URLs), preview, delete, star, and search.',
        'File versioning: automatic version tracking when re-uploading files with the same name.',
        'Collaborative sharing: share files with other users with view/edit permissions.',
        'Trash management: soft delete, restore, permanent delete, and empty trash.',
        'Storage analytics dashboard showing usage breakdown by file type.',
        'Responsive glassmorphic UI with Bootstrap 5 and dark mode.',
        'Production deployment configuration for Render with PostgreSQL and WhiteNoise.',
    ]
    for s in scopes:
        doc.add_paragraph(s, style='List Bullet')
    doc.add_page_break()

def ch2():
    doc.add_heading('2. Theoretical Background', level=1)

    doc.add_heading('2.1 Overview of Data Structures Used', level=2)
    doc.add_paragraph(
        'The VSMfiles system leverages several key data structures through Django\'s ORM:'
    )
    # Table
    t = doc.add_table(rows=7, cols=3)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ['Data Structure', 'Usage', 'Implementation']
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
        t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    data = [
        ['Relational Tables', 'Store user, file, folder, version, and sharing metadata', 'Django Models (SQLite/PostgreSQL)'],
        ['Foreign Key Trees', 'Hierarchical folder structure (self-referencing)', 'Folder model with parent FK'],
        ['Linked Records', 'File version history chain', 'FileVersion model linked to FileVault'],
        ['Hash Maps / Dicts', 'Context data passed to templates, storage stats', 'Python dictionaries'],
        ['Query Sets', 'Filtered, ordered collections of database records', 'Django QuerySet API'],
        ['UUID Tokens', 'Unique share tokens for public file links', 'Python uuid module'],
    ]
    for i, row in enumerate(data):
        for j, cell in enumerate(row):
            t.rows[i + 1].cells[j].text = cell

    doc.add_heading('2.2 Concept and Working of Algorithm', level=2)
    doc.add_paragraph(
        'The core algorithm of VSMfiles revolves around the file lifecycle management pattern:'
    )
    concepts = [
        'Authentication Flow: Users register/login via Django auth or OAuth. Sessions are managed server-side.',
        'Upload Algorithm: Files are validated (size check, storage quota), uploaded to Firebase Storage, and metadata is stored in the database. If a file with the same name exists in the same folder, versioning is triggered.',
        'Versioning Algorithm: When a duplicate filename is detected, the current file metadata is saved as a FileVersion record, and the main FileVault record is updated with the new file data and incremented version number.',
        'Sharing Algorithm: File owner specifies a target username and permission level. A SharedFile record is created linking the file, owner, and recipient with the chosen permission.',
        'Download Algorithm: Access is verified (owner or shared user), a time-limited signed URL is generated from Firebase, and the user is redirected to download.',
        'Trash Algorithm: Soft delete sets is_trashed=True. Permanent delete removes from both database and Firebase Storage.',
    ]
    for c in concepts:
        doc.add_paragraph(c, style='List Bullet')

    doc.add_heading('2.3 Algorithm Steps', level=2)
    doc.add_paragraph('File Upload Algorithm:', style='List Bullet')
    steps = [
        'Step 1: User selects file and optional target folder.',
        'Step 2: Server validates file size against MAX_FILE_SIZE (1GB limit).',
        'Step 3: Server checks user\'s total storage against MAX_STORAGE_PER_USER (10GB).',
        'Step 4: Check for existing file with same name in same folder.',
        'Step 5a: If exists → save current version to FileVersion, update FileVault record, increment version.',
        'Step 5b: If new → upload to Firebase, create new FileVault record with UUID share token.',
        'Step 6: Return success/error message and redirect to dashboard.',
    ]
    for s in steps:
        doc.add_paragraph(s, style='List Number')

    doc.add_heading('2.4 Example Illustration', level=2)
    doc.add_paragraph(
        'Example: User "alice" uploads "report.pdf" (2MB) to the "Documents" folder.\n\n'
        '1. Alice navigates to Documents folder and drops report.pdf in the upload zone.\n'
        '2. Server checks: 2MB < 1GB limit ✓, total usage 50MB + 2MB < 10GB ✓.\n'
        '3. No existing "report.pdf" in Documents → new upload.\n'
        '4. File uploaded to Firebase at path: users/1/uuid_report.pdf.\n'
        '5. FileVault record created with filename, URL, size, share_token.\n'
        '6. Alice sees "report.pdf uploaded!" on dashboard.\n\n'
        'Later, Alice uploads an updated "report.pdf" to the same folder:\n'
        '1. Server detects existing report.pdf → versioning triggered.\n'
        '2. Current v1 saved to FileVersion table.\n'
        '3. FileVault updated with new file data, version incremented to 2.\n'
        '4. Alice can view version history and access both versions.'
    )
    doc.add_page_break()

def ch3():
    doc.add_heading('3. System Design / Implementation Scheme', level=1)

    doc.add_heading('3.1 Flowchart', level=2)
    doc.add_paragraph(
        'System Flow:\n\n'
        'START → User visits site → Authenticated? \n'
        '  → NO: Show Login/Signup page → Register/Login → Dashboard\n'
        '  → YES: Dashboard\n\n'
        'Dashboard → User Action?\n'
        '  → Upload File: Validate size → Check quota → Check duplicate\n'
        '    → Duplicate? YES: Version existing file | NO: Create new record\n'
        '    → Upload to Firebase → Save metadata → Success message\n'
        '  → Create Folder: Validate name → Create in DB → Refresh\n'
        '  → Delete File: Soft delete (move to trash)\n'
        '  → Download File: Check permissions → Generate signed URL → Redirect\n'
        '  → Share File: Find target user → Create SharedFile record\n'
        '  → View Trash: Restore or Permanent Delete options\n'
        '  → Analytics: Calculate storage breakdown → Display charts\n'
        '→ END'
    )

    doc.add_heading('3.2 System Architecture', level=2)
    doc.add_paragraph(
        'VSMfiles follows the Model-View-Template (MVT) architecture of Django:\n\n'
        '┌─────────────────────────────────────────────────┐\n'
        '│                    CLIENT BROWSER               │\n'
        '│  (HTML5 + CSS3 + Bootstrap 5 + JavaScript)      │\n'
        '└──────────────────────┬──────────────────────────┘\n'
        '                       │ HTTP Requests\n'
        '┌──────────────────────▼──────────────────────────┐\n'
        '│              DJANGO WEB SERVER                   │\n'
        '│  ┌──────────┐  ┌──────────┐  ┌──────────────┐  │\n'
        '│  │  URLs     │→│  Views   │→│  Templates    │  │\n'
        '│  │ (routing) │  │ (logic)  │  │ (HTML render)│  │\n'
        '│  └──────────┘  └────┬─────┘  └──────────────┘  │\n'
        '│                     │                            │\n'
        '│  ┌──────────────────▼───────────────────────┐   │\n'
        '│  │          MODELS (ORM Layer)               │   │\n'
        '│  │  FileVault | Folder | FileVersion        │   │\n'
        '│  │  SharedFile | User                       │   │\n'
        '│  └──────────────────┬───────────────────────┘   │\n'
        '└─────────────────────┼───────────────────────────┘\n'
        '          ┌───────────┴───────────┐\n'
        '          ▼                       ▼\n'
        '┌─────────────────┐   ┌───────────────────┐\n'
        '│  SQLite/         │   │  Firebase Cloud   │\n'
        '│  PostgreSQL DB   │   │  Storage          │\n'
        '│  (metadata)      │   │  (file blobs)     │\n'
        '└─────────────────┘   └───────────────────┘'
    )

    doc.add_heading('3.3 Pseudocode', level=2)
    doc.add_paragraph('Upload File Pseudocode:')
    doc.add_paragraph(
        'FUNCTION upload_file(request):\n'
        '    file = request.FILES["file"]\n'
        '    folder = get_folder_from_request(request)\n'
        '    \n'
        '    IF file.size > MAX_FILE_SIZE:\n'
        '        RETURN error("File too large")\n'
        '    \n'
        '    current_usage = SUM(user.files.size)\n'
        '    IF current_usage + file.size > MAX_STORAGE:\n'
        '        RETURN error("Storage limit exceeded")\n'
        '    \n'
        '    existing = FIND file WHERE same name, folder, user\n'
        '    blob_path, url = firebase.upload(file, user.id)\n'
        '    \n'
        '    IF existing:\n'
        '        SAVE current version to FileVersion\n'
        '        UPDATE existing with new data\n'
        '        existing.version += 1\n'
        '    ELSE:\n'
        '        CREATE new FileVault record\n'
        '    \n'
        '    RETURN success message\n'
        'END FUNCTION',
        style='No Spacing'
    )
    doc.add_page_break()

def ch4():
    doc.add_heading('4. Implementation Details', level=1)

    doc.add_heading('4.1 Language / Tools Used', level=2)
    t = doc.add_table(rows=11, cols=3)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ['Category', 'Technology', 'Purpose']
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
        t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    tools = [
        ['Backend Language', 'Python 3.12', 'Server-side logic'],
        ['Web Framework', 'Django 4.2+', 'MVT architecture, ORM, auth'],
        ['Frontend', 'HTML5, CSS3, JavaScript', 'UI structure and interactivity'],
        ['CSS Framework', 'Bootstrap 5', 'Responsive design, components'],
        ['Cloud Storage', 'Firebase Cloud Storage', 'File blob storage'],
        ['Database (Dev)', 'SQLite3', 'Local development database'],
        ['Database (Prod)', 'PostgreSQL', 'Production database'],
        ['Authentication', 'django-allauth', 'OAuth (Google, GitHub)'],
        ['Static Files', 'WhiteNoise', 'Production static file serving'],
        ['Deployment', 'Render', 'Cloud hosting platform'],
    ]
    for i, row in enumerate(tools):
        for j, cell in enumerate(row):
            t.rows[i + 1].cells[j].text = cell

    doc.add_heading('4.2 Execution Steps', level=2)
    steps = [
        'Clone the repository from GitHub.',
        'Create a Python virtual environment: python -m venv .venv',
        'Activate virtual environment: .venv\\Scripts\\activate (Windows)',
        'Install dependencies: pip install -r requirements.txt',
        'Configure .env file with SECRET_KEY, Firebase credentials, and database settings.',
        'Place Firebase service account JSON file in the project root.',
        'Run database migrations: python manage.py migrate',
        'Create a superuser: python manage.py createsuperuser',
        'Start the development server: python manage.py runserver',
        'Access the application at http://127.0.0.1:8000/',
    ]
    for i, s in enumerate(steps, 1):
        doc.add_paragraph(f'Step {i}: {s}', style='List Number')

    doc.add_heading('4.3 Source Code', level=2)
    doc.add_paragraph('The key source code files of the project are listed below:')

    code_files = {
        'vault/models.py': open(os.path.join('vault', 'models.py'), 'r', encoding='utf-8').read(),
        'vault/views.py (key functions)': open(os.path.join('vault', 'views.py'), 'r', encoding='utf-8').read()[:3000],
        'vault/firebase_utils.py': open(os.path.join('vault', 'firebase_utils.py'), 'r', encoding='utf-8').read(),
        'vault/urls.py': open(os.path.join('vault', 'urls.py'), 'r', encoding='utf-8').read(),
    }
    for fname, code in code_files.items():
        doc.add_heading(fname, level=3)
        p = doc.add_paragraph()
        r = p.add_run(code)
        r.font.name = 'Consolas'
        r.font.size = Pt(8)
        p.paragraph_format.space_after = Pt(6)

    doc.add_heading('4.4 Sample Input / Output', level=2)
    doc.add_paragraph(
        'Sample Input:\n'
        '• User registers with username "alice", password "SecurePass123"\n'
        '• User creates folder "Documents"\n'
        '• User uploads "report.pdf" (2.5 MB) to Documents folder\n'
        '• User shares "report.pdf" with user "bob" (view permission)\n\n'
        'Sample Output:\n'
        '• Registration: "Account created successfully!" → Redirected to Dashboard\n'
        '• Folder Creation: "Folder \'Documents\' created!" → Folder appears in dashboard\n'
        '• File Upload: "\'report.pdf\' uploaded!" → File appears in Documents folder with icon\n'
        '• File Sharing: "Shared \'report.pdf\' with bob!" → Bob sees file in "Shared with me"\n'
        '• Download: Browser downloads report.pdf via Firebase signed URL\n'
        '• Storage Analytics: Shows 2.5 MB used of 10 GB (0.02%), 1 PDF file'
    )
    doc.add_page_break()

def ch5():
    doc.add_heading('5. Result and Discussion', level=1)

    doc.add_heading('5.1 Output Analysis', level=2)
    doc.add_paragraph(
        'The VSMfiles system was successfully developed and tested with the following results:'
    )
    t = doc.add_table(rows=9, cols=3)
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    headers = ['Feature', 'Status', 'Remarks']
    for i, h in enumerate(headers):
        t.rows[0].cells[i].text = h
        t.rows[0].cells[i].paragraphs[0].runs[0].bold = True
    results = [
        ['User Authentication', 'Working', 'Login, Signup, OAuth with Google/GitHub'],
        ['File Upload', 'Working', 'Supports all file types up to 1GB'],
        ['File Download', 'Working', 'Secure signed URLs with 60-min expiry'],
        ['Folder Management', 'Working', 'Nested folders with breadcrumb navigation'],
        ['File Versioning', 'Working', 'Auto-version on duplicate filename upload'],
        ['File Sharing', 'Working', 'User-to-user sharing with permissions'],
        ['Trash System', 'Working', 'Soft delete, restore, permanent delete'],
        ['Storage Analytics', 'Working', 'File type breakdown and usage stats'],
    ]
    for i, row in enumerate(results):
        for j, cell in enumerate(row):
            t.rows[i + 1].cells[j].text = cell

    doc.add_heading('5.2 Observations', level=2)
    obs = [
        'The Django framework provided rapid development with built-in authentication, ORM, and admin panel.',
        'Firebase Cloud Storage integration was seamless using the Admin SDK, with automatic local fallback when credentials are unavailable.',
        'The glassmorphic dark-mode UI built with Bootstrap 5 provides a modern, professional user experience.',
        'File versioning works reliably by detecting duplicate filenames within the same folder context.',
        'The signed URL mechanism ensures files are only accessible for a limited time, enhancing security.',
        'WhiteNoise efficiently serves static files in production without requiring a separate CDN.',
        'The system handles edge cases like storage quota exceeded, invalid file types, and permission checks.',
        'PostgreSQL integration via dj-database-url allows easy switching between development and production databases.',
    ]
    for o in obs:
        doc.add_paragraph(o, style='List Bullet')
    doc.add_page_break()

def ch6():
    doc.add_heading('6. Applications', level=1)
    apps = [
        'Personal Cloud Storage: Users can store and access personal files from any device with internet access.',
        'Educational Institutions: Students and faculty can share study materials, assignments, and research documents.',
        'Small Businesses: Teams can collaborate on documents with file sharing and version control.',
        'Freelancers: Share project deliverables with clients via secure shareable links.',
        'Backup Solution: Reliable cloud backup for important documents, images, and media files.',
        'Portfolio Hosting: Designers and developers can store and share portfolio files with clients.',
        'Research Collaboration: Researchers can share datasets and papers with controlled permissions.',
        'Internal File Server: Organizations can deploy VSMfiles as a private, self-hosted file server.',
    ]
    for a in apps:
        doc.add_paragraph(a, style='List Bullet')
    doc.add_page_break()

def ch7():
    doc.add_heading('7. Advantages and Limitations', level=1)
    doc.add_paragraph('Advantages:', style='Heading 2')
    advs = [
        'Open-source and customizable – organizations can modify the system to their needs.',
        'Secure authentication with Django sessions, CSRF protection, and OAuth support.',
        'Firebase Cloud Storage provides scalable, reliable file hosting with CDN benefits.',
        'File versioning eliminates accidental data loss from overwrites.',
        'Collaborative sharing with granular permission controls (view/edit).',
        'Modern, responsive UI works on desktop, tablet, and mobile devices.',
        'Easy deployment on Render with PostgreSQL and WhiteNoise.',
        'Local storage fallback ensures the system works even without Firebase credentials.',
        'Storage analytics help users understand and manage their usage.',
    ]
    for a in advs:
        doc.add_paragraph(a, style='List Bullet')

    doc.add_paragraph('Limitations:', style='Heading 2')
    lims = [
        'Maximum file size limited to 1GB per upload.',
        'Storage quota of 10GB per user in the free tier.',
        'No real-time collaboration (editing documents simultaneously).',
        'No end-to-end encryption for stored files.',
        'Requires Firebase credentials for full cloud storage functionality.',
        'No mobile application – web-only interface.',
        'No file preview for all file types (limited to images, PDFs, video, audio).',
        'OAuth requires additional configuration for Google and GitHub credentials.',
    ]
    for l in lims:
        doc.add_paragraph(l, style='List Bullet')
    doc.add_page_break()

def ch8():
    doc.add_heading('8. Conclusion', level=1)
    doc.add_paragraph(
        'VSMfiles is a fully functional cloud file storage system that demonstrates the practical application '
        'of modern web development technologies. Built with Django and Firebase, the system provides a secure, '
        'scalable, and user-friendly platform for file management.\n\n'
        'The project successfully implements all planned features including user authentication (with OAuth), '
        'file upload/download with Firebase Cloud Storage, hierarchical folder management, file versioning, '
        'collaborative sharing with permissions, trash management, and storage analytics.\n\n'
        'The glassmorphic dark-mode UI provides a premium user experience, while the Django admin panel '
        'allows administrators to manage users and files efficiently. The system is production-ready with '
        'PostgreSQL support, WhiteNoise for static files, and Render deployment configuration.\n\n'
        'Future enhancements could include end-to-end encryption, real-time collaboration, mobile applications, '
        'larger storage tiers, and integration with additional cloud providers like AWS S3 or Google Cloud Storage.\n\n'
        'Overall, VSMfiles demonstrates proficiency in full-stack web development, cloud integration, '
        'database design, authentication systems, and modern UI/UX principles.'
    )
    doc.add_page_break()

def ch9():
    doc.add_heading('9. References', level=1)
    refs = [
        'Django Documentation – https://docs.djangoproject.com/',
        'Firebase Cloud Storage Documentation – https://firebase.google.com/docs/storage',
        'Bootstrap 5 Documentation – https://getbootstrap.com/docs/5.3/',
        'django-allauth Documentation – https://docs.allauth.org/',
        'WhiteNoise Documentation – http://whitenoise.evans.io/',
        'Python Documentation – https://docs.python.org/3/',
        'Render Deployment Guide – https://render.com/docs',
        'dj-database-url – https://pypi.org/project/dj-database-url/',
        'python-dotenv – https://pypi.org/project/python-dotenv/',
        'Firebase Admin SDK for Python – https://firebase.google.com/docs/admin/setup',
    ]
    for i, r in enumerate(refs, 1):
        doc.add_paragraph(f'[{i}] {r}')

# --- Generate ---
add_title_page()
add_toc()
ch1()
ch2()
ch3()
ch4()
ch5()
ch6()
ch7()
ch8()
ch9()

output_path = os.path.join(os.path.dirname(__file__), 'VSMfiles_Project_Report.docx')
doc.save(output_path)
print(f'Report saved to: {output_path}')
