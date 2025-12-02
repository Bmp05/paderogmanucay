from flask import Blueprint, render_template, Flask, request, redirect, url_for, flash
from .decorators import login_required, role_required
from .models import db, Employee
bp = Blueprint("main", __name__)

@bp.route("/")
def index():
    employee= Employee.query.all()
    return render_template('admin/index.html', employee=employee)

@bp.route("/dashboard")
@login_required
def dashboard():
    employee = Employee.query.all()
    return render_template('dashboard.html', employee=employee)

@bp.route("/admin")
@login_required
@role_required("admin")
def admin_area():
    employee= employee.query.all()
    return render_template('admin/index.html', employee=employee)


#crud operation


@bp.route('/add', methods=['GET', 'POST'])
def add_employee():
    if request.method == 'POST':
        Name = request.form['name']
        Membership = request.form['Membership_type']
        Dailyrate = request.form['Dailyrate']
        net_pay = request.form['Net_pay']
        new_employee = Employee(Fullname=Fullname, Membership=Membership, Dailyrate=Dailyrate)
        db.session.add(new_employee)
        db.session.commit()
        flash('Employee added successfully!')
        return redirect(url_for('main.index'))
    return render_template('admin/add.html')

# --- Update Route ---
@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_employee(id):
    Employee= Employee.query.get_or_404(id)
    if request.method == 'POST':
        employee.name = request.form['name']
        employee.membership = request.form['membership']
        employee.course = request.form['Dailyrate']
        employee.Net_pay = request.form['Net_pay']
        db.session.commit()
        flash('employee updated successfully!')
        return redirect(url_for('index'))
    return render_template('admin/edit.html',employee=employee)

# --- Delete Route ---
@bp.route('/delete/<int:id>')
def delete_employee(id):
    employee = employee.query.get_or_404(id)
    db.session.delete(employee)
    db.session.commit()
    flash('Employee deleted successfully!')
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
