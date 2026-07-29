# work-to-do

✅ Activities are stored permanently in activities.csv

✅ Existing activities are loaded automatically when the dashboard opens

✅ Users can:

Add activities
Edit Activity, Location, and Category directly in the table
Change Status (Pending/Completed)
Delete activities

✅ All modifications are written back to the CSV file through the backend.

How to run
Install Flask:

pip install flask

Place these three files in the same folder:

dashboard_backend.html
app.py
activities.csv

Start the server:

python app.py

Open:

http://127.0.0.1:5000

My recommendation for the next version

For your work, I'd recommend expanding this into a professional planning system with:

📅 Calendar (Day/Week/Month)
📈 Gantt Chart
🗂 Kanban Board (Drag & Drop)
🔍 Search & Filters
📎 Document Attachments
🔔 Reminders and Notifications
📤 Excel Import/Export
👥 Multiple Users with Login
📊 Dashboard Charts
📝 Meeting Minutes linked to activities
📚 Project-wise activity tracking
🔄 Automatic backup of CSV files
📄 PDF report generation
