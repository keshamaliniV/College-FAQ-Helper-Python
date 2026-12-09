Name="Keshamalini"
College="J J College of Engineering and Technology"
Year="3rd"
print("Name: ",Name)
print("College: ",College)
print("Year: ",Year)
attendance=65
if attendance>=75:
    print("Eligible to write exam")
else:
    print("Not eligible to write exam",attendance,"Percent.")
    topics=["IT","CSE","AIDS"]
    for topic in topics:
        print("Students ask about department ",topic)