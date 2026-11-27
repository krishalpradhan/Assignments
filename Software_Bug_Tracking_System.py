#Software Bug Tracking System

#1. Project Details
project_name = input("Please enter the name of your project:")

#Bug Details
bug_ID = input("Enter your Bug ID:")
bug_description = input("Enter your Bug Description:")
bug_severity_score = int(input("Rate your Bug Severity Score between 1-5:"))

#Estimated time and rate
testing_estimated_hours = float(input("Enter the estimated hours to fix the bug:"))
testing_hourly_rate = float(input("Enter Developer's hourly rate:"))

#State of Bug
bug_state = input("Is the bug reproducible(Y/N):")

#Calculate estimated Fixing Cost
fixing_cost = testing_estimated_hours * testing_hourly_rate

#Calculate testing time
testing_time = 0.25 * testing_estimated_hours

#Total estimated development time & cost.
total_time = testing_estimated_hours + testing_time
testing_cost = testing_hourly_rate * testing_estimated_hours
total_cost = testing_cost + fixing_cost

#Comparison Operators
critical_level = bug_severity_score >= 4
fixing_time = testing_estimated_hours > 8
estimated_cost = total_cost > 1000
bug_attention = critical_level and bug_state == "yes"

#Bug report
print("\n-------- BUG REPORT --------")

print(f"Project Name: {project_name}")
print(f"Bug ID: {bug_ID}")
print(f"Bug Description: {bug_description}")

print("\n")
print(f"Bug Severity Score: {bug_severity_score}")

print(f"Estimated hours to fix the bug: {testing_estimated_hours}")
print(f"Developer's Hourly rate: {testing_hourly_rate:.2f}")

print("\n")
print(f"Reproducibility of Bug: {bug_state}")
print(f"Fixing cost for the bug: {fixing_cost:.2f}")
print(f"Testing hours for the bug: {testing_time:.2f}")

print("\n")
print(f"Total estimated Development Time: {total_time:.2f}")
print(f"Testing cost for the bug: {testing_cost:.2f}")
print(f"Total estimated Development Cost: {total_cost}")

print("\n")
print(f"Does fixing requires more time?: {fixing_time}")
print(f"Does estimated cost exceed $1000?: {estimated_cost}")
print(f"Does the bug require more attention?: {bug_attention}")

print("\n-------- BUG REPORT END --------")
