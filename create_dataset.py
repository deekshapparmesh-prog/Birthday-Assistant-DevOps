import pandas as pd
from pathlib import Path

# Excel file location
file_path = Path("data/people.xlsx")

# Create data folder if it does not exist
file_path.parent.mkdir(parents=True, exist_ok=True)

# Dataset columns
columns = [
    "Person_ID",
    "Name",
    "Nickname",
    "DOB",
    "Place_of_Stay",
    "Relationship",
    "Relationship_Group",
    "Relationship_Detail",
    "Notes"
]

# 100 fictional people from the project manual
records = [
    ("P001", "Lakshmi Rao", "Lakshmi", "1982-12-14", "Davanagere", "Wife", "", "Spouse", ""),
    ("P002", "Raghavendra Gowda", "Appa", "1952-03-09", "Davanagere", "Father", "", "Father", ""),
    ("P003", "Shantha Gowda", "Amma", "1957-08-22", "Davanagere", "Mother", "", "Mother", ""),
    ("P004", "Rahul Patil", "Rahul", "2004-09-18", "Bengaluru", "Nephew", "", "Sister's son", ""),
    ("P005", "Ananya Patil", "Anu", "2008-09-27", "Mysuru", "Niece", "", "Brother's daughter", ""),
    ("P006", "Nikhil Hegde", "Nikhil", "2001-10-03", "Dharwad", "Nephew", "", "Brother's son", ""),
    ("P007", "Varsha Hegde", "Varsha", "2006-01-12", "Hubballi", "Niece", "", "Brother's daughter", ""),
    ("P008", "Sanjay Rao", "Sanju", "1978-11-30", "Bengaluru", "Brother", "", "Brother", ""),
    ("P009", "Aditya Joshi", "Aditya", "2001-09-05", "Tumakuru", "Friend", "", "Family friend", ""),
    ("P010", "Yashaswini Rao", "", "1986-07-07", "Hassan", "Sister", "", "", ""),
    ("P011", "Nikhil Bhat", "", "2006-09-25", "Hassan", "Nephew", "", "Sister's son", ""),
    ("P012", "Kiran Hegde", "Kiran", "2001-07-18", "Hassan", "Student", "", "Former student", ""),
    ("P013", "Vinay Rao", "", "1966-05-19", "Haveri", "Uncle", "", "", ""),
    ("P014", "Bhavana Reddy", "Bhavana", "1976-03-10", "Hassan", "Colleague", "", "University colleague", ""),
    ("P015", "Darshan Patil", "Darshan", "2000-01-05", "Hubballi", "Colleague", "", "University colleague", ""),
    ("P016", "Sneha Shetty", "Sneha", "2012-10-16", "Belagavi", "Student", "", "Current student", ""),
    ("P017", "Sanjay M", "", "1954-07-07", "Hubballi", "Uncle", "", "", ""),
    ("P018", "Shruthi Bhat", "", "1973-03-21", "Shivamogga", "Neighbour", "", "", ""),
    ("P019", "Pranav Kulkarni", "Pranav", "1990-09-16", "Dharwad", "Cousin", "", "Maternal cousin", ""),
    ("P020", "Rashmi Sharma", "", "1974-10-14", "Bengaluru", "Colleague", "", "University colleague", ""),
    ("P021", "Vaishnavi Naik", "Vaishnavi", "1978-11-19", "Chitradurga", "Friend", "", "College friend", ""),
    ("P022", "Nayana Kumar", "Nayana", "1983-10-01", "Hubballi", "Sister-in-law", "", "", ""),
    ("P023", "Pooja N", "Pooja", "1987-03-25", "Dharwad", "Colleague", "", "Department colleague", ""),
    ("P024", "Pranav Rao", "Pranav", "2001-06-20", "Belagavi", "Friend", "", "Family friend", ""),
    ("P025", "Aditya Gowda", "Aditya", "1994-01-22", "Ranebennur", "Brother-in-law", "", "", ""),
    ("P026", "Lakshmi Sharma", "Lakshmi", "2011-04-20", "Davanagere", "Niece", "", "Brother's daughter", ""),
    ("P027", "Aditya Patil", "Aditya", "1976-02-11", "Chitradurga", "Brother", "", "", ""),
    ("P028", "Soumya Reddy", "Soumya", "1976-09-08", "Ranebennur", "Sister", "", "", ""),
    ("P029", "Kavya S", "", "1990-01-27", "Chitradurga", "Cousin", "", "Maternal cousin", ""),
    ("P030", "Meera Bhat", "Meera", "1968-04-13", "Tumakuru", "Colleague", "", "University colleague", ""),
    ("P031", "Sneha Sharma4", "Sneha", "1984-03-07", "Dharwad", "Cousin", "", "Paternal cousin", ""),
    ("P032", "Shilpa R", "Shilpa", "2004-07-10", "Bengaluru", "Niece", "", "Brother's daughter", ""),
    ("P033", "Pranav S", "", "1956-08-27", "Harihar", "Uncle", "", "", ""),
    ("P034", "Kavya Kulkarni", "Kavya", "1966-03-05", "Haveri", "Colleague", "", "University colleague", ""),
    ("P035", "Pallavi Kulkarni", "", "1977-09-09", "Mangaluru", "Wife", "", "", ""),
    ("P036", "Manjunath Kumar", "", "1988-11-27", "Mangaluru", "Neighbour", "", "", ""),
    ("P037", "Vaishnavi Murthy", "Vaishnavi", "1981-07-12", "Mysuru", "Sister-in-law", "", "", ""),
    ("P038", "Chethan Prasad", "Chethan", "1994-01-23", "Dharwad", "Cousin", "", "Paternal cousin", ""),
    ("P039", "Aarav Gowda", "Aarav", "1977-02-08", "Ranebennur", "Colleague", "", "Department colleague", ""),
    ("P040", "Deepa Sharma", "Deepa", "2003-06-19", "Mangaluru", "Niece", "", "Spouse's sibling's daughter", ""),
    ("P041", "Aarav Prasad", "", "1993-03-20", "Hubballi", "Cousin", "", "Maternal cousin", ""),
    ("P042", "Kavya Patil", "", "1984-05-28", "Belagavi", "Cousin", "", "Maternal cousin", ""),
    ("P043", "Aarav Shetty", "Aarav", "2008-10-04", "Hassan", "Student", "", "Former student", ""),
    ("P044", "Nikhil Reddy", "Nikhil", "1994-08-14", "Mysuru", "Friend", "", "Family friend", ""),
    ("P045", "Usha Kulkarni", "Usha", "2005-04-03", "Mysuru", "Niece", "", "Brother's daughter", ""),
    ("P046", "Nikhil Rao", "Nikhil", "1971-10-03", "Chitradurga", "Uncle", "", "", ""),
    ("P047", "Varun Kumar", "", "2012-12-17", "Mangaluru", "Nephew", "", "Brother's son", ""),
    ("P048", "Yashaswini K", "Yashaswini", "2000-06-01", "Mysuru", "Niece", "", "Spouse's sibling's daughter", ""),
    ("P049", "Yashaswini Murthy", "Yashaswini", "2003-10-21", "Hubballi", "Niece", "", "Sister's daughter", ""),
    ("P050", "Harish K", "Harish", "1978-02-04", "Shivamogga", "Brother", "", "", ""),
    ("P051", "Divya Naik", "", "1970-12-03", "Ballari", "Friend", "", "College friend", ""),
    ("P052", "Rohan Hegde", "Rohan", "2000-11-03", "Shivamogga", "Nephew", "", "Sister's son", ""),
    ("P053", "Vidya Shetty", "Vidya", "1965-05-21", "Shivamogga", "Aunt", "", "", ""),
    ("P054", "Aditya Sharma", "", "2012-03-05", "Ranebennur", "Student", "", "Current student", ""),
    ("P055", "Manjunath Prasad", "", "1984-10-06", "Davanagere", "Brother", "", "", ""),
    ("P056", "Anand Sharma", "", "1984-09-15", "Davanagere", "Brother-in-law", "", "", ""),
    ("P057", "Rashmi Shetty", "Rashmi", "1985-03-24", "Mysuru", "Cousin", "", "Maternal cousin", ""),
    ("P058", "Priya Hegde", "Priya", "2000-06-19", "Mysuru", "Student", "", "Current student", ""),
    ("P059", "Lakshmi Reddy", "Lakshmi", "2003-07-27", "Chitradurga", "Niece", "", "Sister's daughter", ""),
    ("P060", "Lakshmi Kumar", "Lakshmi", "1974-09-23", "Tumakuru", "Colleague", "", "University colleague", ""),
    ("P061", "Shreyas Desai", "", "1977-12-16", "Harihar", "Cousin", "", "Paternal cousin", ""),
    ("P062", "Ananya S", "Ananya", "2012-05-01", "Davanagere", "Niece", "", "Spouse's sibling's daughter", ""),
    ("P063", "Deepak Hegde", "Deepak", "2006-09-20", "Ballari", "Student", "", "Former student", ""),
    ("P064", "Vidya Gowda", "Vidya", "1955-01-21", "Hassan", "Aunt", "", "", ""),
    ("P065", "Harish Joshi", "Harish", "1948-12-13", "Mangaluru", "Uncle", "", "", ""),
    ("P066", "Pallavi R", "Pallavi", "1953-06-06", "Ranebennur", "Aunt", "", "", ""),
    ("P067", "Vijay Shetty", "Vijay", "2011-11-28", "Tumakuru", "Nephew", "", "Sister's son", ""),
    ("P068", "Priya Patil", "Priya", "2003-06-05", "Davanagere", "Niece", "", "Brother's daughter", ""),
    ("P069", "Karthik Patil", "Karthik", "1989-10-26", "Chitradurga", "Brother-in-law", "", "", ""),
    ("P070", "Karthik Hegde", "Karthik", "1999-08-01", "Belagavi", "Nephew", "", "Spouse's sibling's son", ""),
    ("P071", "Chaitra Rao", "Chaitra", "1954-09-01", "Dharwad", "Aunt", "", "", ""),
    ("P072", "Nikhil S6", "Nikhil", "1955-06-14", "Hassan", "Uncle", "", "", ""),
    ("P073", "Rashmi Kulkarni", "Rashmi", "2009-03-23", "Dharwad", "Niece", "", "Brother's daughter", ""),
    ("P074", "Darshan M", "Darshan", "2001-08-11", "Harihar", "Nephew", "", "Brother's son", ""),
    ("P075", "Deepa R", "", "1981-02-18", "Haveri", "Sister-in-law", "", "", ""),
    ("P076", "Yashaswini Reddy", "Yashaswini", "2009-02-20", "Tumakuru", "Student", "", "Current student", ""),
    ("P077", "Sanjay Naik", "", "1975-09-25", "Ballari", "Brother", "", "", ""),
    ("P078", "Chaitra Joshi", "Chaitra", "2000-03-14", "Hubballi", "Niece", "", "Brother's daughter", ""),
    ("P079", "Anand Rao", "Anand", "1974-08-27", "Chitradurga", "Uncle", "", "", ""),
    ("P080", "Ganesh Hegde", "Ganesh", "1949-06-03", "Haveri", "Uncle", "", "", ""),
    ("P081", "Girish Bhat", "Girish", "1970-01-21", "Mangaluru", "Uncle", "", "", ""),
    ("P082", "Pooja Patil", "Pooja", "1969-10-06", "Bengaluru", "Aunt", "", "", ""),
    ("P083", "Kiran R", "Kiran", "2006-04-13", "Belagavi", "Nephew", "", "Sister's son", ""),
    ("P084", "Shreyas Rao9", "", "1969-04-14", "Tumakuru", "Uncle", "", "", ""),
    ("P085", "Usha K", "Usha", "1990-10-09", "Dharwad", "Sister", "", "", ""),
    ("P086", "Divya Patil", "Divya", "1987-12-10", "Harihar", "Sister-in-law", "", "", ""),
    ("P087", "Harini Bhat", "Harini", "1953-08-22", "Bengaluru", "Aunt", "", "", ""),
    ("P088", "Pooja Joshi", "Pooja", "2001-09-04", "Bengaluru", "Student", "", "Current student", ""),
    ("P089", "Aditya Reddy", "Aditya", "1968-08-10", "Haveri", "Friend", "", "Family friend", ""),
    ("P090", "Ganesh Prasad", "Ganesh", "2003-11-01", "Haveri", "Nephew", "", "Spouse's sibling's son", ""),
    ("P091", "Bhavana Kulkarni6", "", "1999-06-22", "Ranebennur", "Niece", "", "Brother's daughter", ""),
    ("P092", "Shruthi R", "", "2002-10-17", "Davanagere", "Niece", "", "Sister's daughter", ""),
    ("P093", "Akash Gowda", "Akash", "1960-07-03", "Harihar", "Father", "", "", ""),
    ("P094", "Meera Kumar", "Meera", "1985-01-24", "Tumakuru", "Colleague", "", "Department colleague", ""),
    ("P095", "Chaitra Gowda", "Chaitra", "1968-01-17", "Davanagere", "Aunt", "", "", ""),
    ("P096", "Arjun Rao", "Arjun", "1976-05-12", "Harihar", "Colleague", "", "Department colleague", ""),
    ("P097", "Nayana Joshi", "Nayana", "2004-09-06", "Mangaluru", "Niece", "", "Sister's daughter", ""),
    ("P098", "Bharath Rao", "Bharath", "2001-09-02", "Davanagere", "Nephew", "", "Spouse's sibling's son", ""),
    ("P099", "Vinay Desai", "", "2007-07-28", "Davanagere", "Nephew", "", "Brother's son", ""),
    ("P100", "Asha M", "Asha", "2008-09-20", "Tumakuru", "Niece", "", "Spouse's sibling's daughter", "")
]

# Convert records into a DataFrame
df = pd.DataFrame(records, columns=columns)

# Convert DOB into date format
df["DOB"] = pd.to_datetime(df["DOB"])

# Save the Excel workbook
df.to_excel(file_path, index=False)

print("Dataset created successfully!")
print("Total people:", len(df))
print("Excel file saved at:", file_path.resolve())