from flask import Blueprint, render_template, session, redirect, url_for

faculty_feature_bp = Blueprint("faculty_feature", __name__)

feature_info = {
    "mcq": ("MCQ Generator", "bx bx-list-ol", "Generate multiple-choice questions automatically using AI and customizable templates."),
    "visual": ("Performance Visualization", "bx bx-bar-chart-alt-2", "Visualize student performance, question statistics, and paper difficulty with interactive charts and dashboards."),
    "predict": ("Predictive Analytics", "bx bx-analyse", "Identify at-risk students or topics needing revision using predictive analytics and data trends."),
    "collab": ("Collaboration", "bx bx-group", "Co-create, review, and comment on question papers with other faculty members in real time."),
    "grade": ("Automated Grading", "bx bx-check-shield", "Auto-grade objective questions and get AI-assisted grading for subjective answers. Provide instant feedback to students."),
    "syllabus": ("Syllabus Mapping", "bx bx-map", "Map questions to syllabus units and outcomes. Track coverage and identify gaps automatically."),
    "cloud": ("Cloud Storage", "bx bx-cloud-upload", "Securely store and backup all your data in the cloud for easy access and recovery."),
    "msg": ("In-app Messaging", "bx bx-message-dots", "Communicate with faculty and admin using built-in messaging tools."),
    "api": ("API & Integration", "bx bx-plug", "Integrate with LMS, ERP, and other tools using our REST API.")
}

def make_view(title, icon, desc):
    def view():
        user = session.get("user")
        session_expiry_ts = None
        if user and session.get('_session_start'):
            from flask import current_app
            session_lifetime = current_app.permanent_session_lifetime.total_seconds() if hasattr(current_app, 'permanent_session_lifetime') else 3600
            session_start = session.get('_session_start')
            import time
            try:
                from datetime import datetime
                if hasattr(session_start, 'timestamp'):
                    session_start_ts = session_start.timestamp()
                else:
                    session_start_ts = datetime.strptime(str(session_start), "%Y-%m-%d %H:%M:%S.%f").timestamp()
            except Exception:
                session_start_ts = time.time()
            session_expiry_ts = int(session_start_ts + session_lifetime)
        if not user or user.get("role") != "faculty":
            return redirect(url_for("login"))
        return render_template(
            "faculty/feature_desc.html",
            feature_title=title,
            feature_icon=icon,
            feature_desc=desc,
            session_expiry_ts=session_expiry_ts
        )
    return view

for route, (title, icon, desc) in feature_info.items():
    endpoint = f"faculty_{route}"
    path = f"/faculty/{route}"
    view_func = make_view(title, icon, desc)
    view_func.__name__ = f"view_{route}"
    faculty_feature_bp.add_url_rule(path, endpoint, view_func)
