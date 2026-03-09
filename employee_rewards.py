import os

class Employee:
    def __init__(self, employee_id, employee_name, basic_salary, productivity_score, attendance_rate):
        self.employee_id = employee_id
        self.employee_name = employee_name
        self.basic_salary = basic_salary
        self.productivity_score = productivity_score
        self.attendance_rate = attendance_rate

    def calculateProductivityBonus(self):
        if 90 <= self.productivity_score <= 100:
            return 0.18 * self.basic_salary
        elif 80 <= self.productivity_score <= 89:
            return 0.10 * self.basic_salary
        elif 70 <= self.productivity_score <= 79:
            return 0.05 * self.basic_salary
        return 0

    def calculateAttendanceReward(self):
        if self.attendance_rate >= 97:
            return 5000
        elif 92 <= self.attendance_rate <= 96:
            return 2000
        return 0

    def calculateTotalReward(self):
        return self.calculateProductivityBonus() + self.calculateAttendanceReward()

class TeamLeader(Employee):
    def calculateLeadershipBonus(self):
        return 0.10 * self.basic_salary

    def calculateTotalReward(self):
        # Overrides parent method to include leadership bonus
        return super().calculateTotalReward() + self.calculateLeadershipBonus()

def generate_report(employees):
    report = "BRIGHTWAVE LOGISTICS LTD - EMPLOYEE REWARDS REPORT\n"
    report += "="*60 + "\n"
    report += f"{'ID':<10} {'Name':<20} {'Role':<15} {'Total Reward (Ksh)':<15}\n"
    report += "-"*60 + "\n"
    
    for emp in employees:
        role = "Team Leader" if isinstance(emp, TeamLeader) else "Employee"
        report += f"{emp.employee_id:<10} {emp.employee_name:<20} {role:<15} {emp.calculateTotalReward():<15,.2f}\n"
    return report

def main():
    desktop = os.path.join(os.path.expanduser("~"), "Desktop")
    project_dir = os.path.join(desktop, "BrightWaveRewardsSystem")
    if not os.path.exists(project_dir):
        os.makedirs(project_dir)
        print(f"Directory created at: {project_dir}")

    employees = []
    
    while True:
        print("\n--- Enter Employee Details ---")
        try:
            emp_id = input("Employee ID: ")
            name = input("Employee Name: ")
            salary = float(input("Basic Salary (Ksh): "))
            prod_score = float(input("Productivity Score (0-100): "))
            attn_rate = float(input("Attendance Rate (0-100): "))
            is_leader = input("Is this a Team Leader? (y/n): ").lower() == 'y'

            if not (0 <= prod_score <= 100 and 0 <= attn_rate <= 100):
                print("Error: Scores must be between 0 and 100.")
                continue

            if is_leader:
                emp = TeamLeader(emp_id, name, salary, prod_score, attn_rate)
            else:
                emp = Employee(emp_id, name, salary, prod_score, attn_rate)
            
            employees.append(emp)

        except ValueError:
            print("Invalid input! Please enter numeric values for salary and scores.")
            continue

        if input("Add another? (y/n): ").lower() != 'y':
            break

    report_content = generate_report(employees)
    file_path = os.path.join(project_dir, "EmployeeRewardsReport.txt")
    
    with open(file_path, "w") as f:
        f.write(report_content)
    
    print(f"\nSuccess! Report saved to: {file_path}")

if __name__ == "__main__":
    main()
