from flask import Blueprint, render_template, request, redirect, url_for, flash
from .db import query
from .forms import get_form_fields

bp = Blueprint("routes", __name__)

@bp.route("/")
def home():
    totals = query("SELECT 'drivers' as k, COUNT(*) as v FROM drivers                     UNION ALL SELECT 'vehicles', COUNT(*) FROM vehicles                     UNION ALL SELECT 'officers', COUNT(*) FROM officers                     UNION ALL SELECT 'violations', COUNT(*) FROM violations                     UNION ALL SELECT 'challans', COUNT(*) FROM challans")
    metrics = {row['k']: row['v'] for row in totals} if totals else {}
    return render_template("index.html", metrics=metrics)

@bp.route("/drivers")
def drivers_list():
    rows = query("SELECT * FROM drivers ORDER BY driver_id DESC")
    return render_template("drivers_list.html", rows=rows)

@bp.route("/drivers/add", methods=["GET", "POST"])
def drivers_add():
    if request.method == "POST":
        data = get_form_fields("name", "address", "age", "phone", "license_no", cast={"age": int})
        sql = "INSERT INTO drivers(name, address, age, phone, license_no) VALUES (%s,%s,%s,%s,%s)"
        query(sql, (data["name"], data["address"], data["age"], data["phone"], data["license_no"]), fetch=None)
        flash("Driver added")
        return redirect(url_for("routes.drivers_list"))
    return render_template("drivers_add.html")

@bp.route("/vehicles")
def vehicles_list():
    rows = query("""
        SELECT v.*, d.name AS driver_name
        FROM vehicles v
        LEFT JOIN drivers d ON v.driver_id = d.driver_id
        ORDER BY vehicle_id DESC
    """)
    return render_template("vehicles_list.html", rows=rows)

@bp.route("/vehicles/add", methods=["GET", "POST"])
def vehicles_add():
    drivers = query("SELECT driver_id, name FROM drivers ORDER BY name ASC")
    if request.method == "POST":
        data = get_form_fields("driver_id", "registration_no", "model_no", "vehicle_type")
        sql = "INSERT INTO vehicles(driver_id, registration_no, model_no, vehicle_type) VALUES (%s,%s,%s,%s)"
        query(sql, (data["driver_id"], data["registration_no"], data["model_no"], data["vehicle_type"]), fetch=None)
        flash("Vehicle added")
        return redirect(url_for("routes.vehicles_list"))
    return render_template("vehicles_add.html", drivers=drivers)

@bp.route("/officers")
def officers_list():
    rows = query("SELECT * FROM officers ORDER BY officer_id DESC")
    return render_template("officers_list.html", rows=rows)

@bp.route("/officers/add", methods=["GET","POST"])
def officers_add():
    if request.method == "POST":
        data = get_form_fields("name", "rank")
        query("INSERT INTO officers(name, rank) VALUES (%s,%s)", (data["name"], data["rank"]), fetch=None)
        flash("Officer added")
        return redirect(url_for("routes.officers_list"))
    return render_template("officers_add.html")

@bp.route("/violations")
def violations_list():
    rows = query("SELECT * FROM violations ORDER BY violation_id DESC")
    return render_template("violations_list.html", rows=rows)

@bp.route("/violations/add", methods=["GET","POST"])
def violations_add():
    if request.method == "POST":
        data = get_form_fields("violation_type", "description", "fine_amount")
        query("INSERT INTO violations(violation_type, description, fine_amount) VALUES (%s,%s,%s)",
              (data["violation_type"], data["description"], data["fine_amount"]), fetch=None)
        flash("Violation added")
        return redirect(url_for("routes.violations_list"))
    return render_template("violations_add.html")

@bp.route("/challans")
def challans_list():
    rows = query("""
        SELECT c.*, v.registration_no, d.name as driver_name, o.name as officer_name, viol.violation_type
        FROM challans c
        LEFT JOIN vehicles v ON c.vehicle_id = v.vehicle_id
        LEFT JOIN drivers d ON v.driver_id = d.driver_id
        LEFT JOIN officers o ON c.officer_id = o.officer_id
        LEFT JOIN violations viol ON c.violation_id = viol.violation_id
        ORDER BY challan_id DESC
    """)
    return render_template("challans_list.html", rows=rows)

@bp.route("/challans/issue", methods=["GET","POST"])
def challans_issue():
    vehicles = query("SELECT vehicle_id, registration_no FROM vehicles ORDER BY vehicle_id DESC")
    officers = query("SELECT officer_id, name FROM officers ORDER BY name ASC")
    violations = query("SELECT violation_id, violation_type FROM violations ORDER BY violation_id DESC")
    if request.method == "POST":
        data = get_form_fields("vehicle_id", "officer_id", "violation_id", "zone", "location", "date", "fine_status")
        sql = """INSERT INTO challans(vehicle_id, officer_id, violation_id, zone, location, date, fine_status)
                 VALUES (%s,%s,%s,%s,%s,%s,%s)"""
        query(sql, (data["vehicle_id"], data["officer_id"], data["violation_id"], data["zone"],
                    data["location"], data["date"], data["fine_status"]), fetch=None)
        flash("Challan issued")
        return redirect(url_for("routes.challans_list"))
    return render_template("challans_issue.html", vehicles=vehicles, officers=officers, violations=violations)

@bp.route("/queries")
def queries_menu():
    return render_template("queries_menu.html")

@bp.route("/queries/unpaid")
def q_unpaid():
    rows = query("""
        SELECT c.challan_id, d.name AS driver, v.registration_no, viol.violation_type, c.date, c.zone, c.location
        FROM challans c
        JOIN vehicles v ON c.vehicle_id = v.vehicle_id
        JOIN drivers d ON v.driver_id = d.driver_id
        JOIN violations viol ON c.violation_id = viol.violation_id
        WHERE c.fine_status = 'UNPAID'
        ORDER BY c.date DESC
    """)
    return render_template("query_table.html", title="Unpaid Challans", rows=rows)

@bp.route("/queries/by_driver")
def q_by_driver():
    driver_name = request.args.get("name", "")
    rows = []
    if driver_name:
        rows = query("""
            SELECT d.name, v.registration_no, viol.violation_type, c.date, c.fine_status
            FROM drivers d
            JOIN vehicles v ON d.driver_id = v.driver_id
            JOIN challans c ON v.vehicle_id = c.vehicle_id
            JOIN violations viol ON c.violation_id = viol.violation_id
            WHERE d.name LIKE %s
            ORDER BY c.date DESC
        """, (f"%{driver_name}%",))
    return render_template("query_by_driver.html", rows=rows, driver_name=driver_name)

@bp.route("/queries/challans_per_officer")
def q_challans_per_officer():
    rows = query("""
        SELECT o.name AS officer, COUNT(*) AS total_challans
        FROM challans c
        JOIN officers o ON c.officer_id = o.officer_id
        GROUP BY o.officer_id, o.name
        ORDER BY total_challans DESC
    """)
    return render_template("query_table.html", title="Challans per Officer", rows=rows)

@bp.route("/queries/fine_by_type")
def q_fine_by_type():
    rows = query("""
        SELECT v.violation_type, SUM(v.fine_amount) AS total_fine, COUNT(*) AS count_challans
        FROM challans c
        JOIN violations v ON c.violation_id = v.violation_id
        WHERE c.fine_status = 'PAID'
        GROUP BY v.violation_type
        ORDER BY total_fine DESC
    """)
    return render_template("query_table.html", title="Total Fine Collected per Violation Type", rows=rows)

@bp.route("/queries/challans_between", methods=["GET"])
def q_challans_between():
    start = request.args.get("start", "")
    end = request.args.get("end", "")
    rows = []
    if start and end:
        rows = query("""
            SELECT c.challan_id, d.name AS driver, v.registration_no, viol.violation_type, c.date, c.fine_status
            FROM challans c
            JOIN vehicles v ON c.vehicle_id = v.vehicle_id
            JOIN drivers d ON v.driver_id = d.driver_id
            JOIN violations viol ON c.violation_id = viol.violation_id
            WHERE c.date BETWEEN %s AND %s
            ORDER BY c.date DESC
        """, (start, end))
    return render_template("query_between.html", rows=rows, start=start, end=end)

@bp.route("/queries/vehicles_repeat")
def q_vehicles_repeat():
    rows = query("""
        SELECT v.registration_no, COUNT(*) AS violations_count
        FROM challans c
        JOIN vehicles v ON c.vehicle_id = v.vehicle_id
        GROUP BY v.vehicle_id, v.registration_no
        HAVING COUNT(*) > 1
        ORDER BY violations_count DESC
    """)
    return render_template("query_table.html", title="Vehicles with > 1 Violation", rows=rows)

@bp.route("/queries/vehicles_by_city")
def q_vehicles_by_city():
    city = request.args.get("city", "")
    rows = []
    if city:
        rows = query("""
            SELECT d.name, d.address, v.registration_no, v.model_no
            FROM drivers d
            JOIN vehicles v ON d.driver_id = v.driver_id
            WHERE d.address LIKE %s
            ORDER BY d.name ASC
        """, (f"%{city}%",))
    return render_template("query_by_city.html", rows=rows, city=city)
