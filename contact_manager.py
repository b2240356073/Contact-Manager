import sys
def run_manager(contacts_list):
    """The run manager function is for displaying the menu.
    It keeps running until the user logs out.
    It takes input from the user and allows them to navigate to the necessary sections.
    """
    while True:
        print("\n--- MAIN MENU ---")
        print("1. Add New Contact")
        print("2. View All Contacts")
        print("3. Edit Contact")
        print("4. Delete Contact")
        print("5. Exit")
        print("-----------------")
        #The spaces in the user’s input are cleaned using .strip().
        choice1=input("Enter your choice(1-5): ").strip()
        if choice1 == "1":
            add_contact(contacts_list)
        elif choice1 == "2":
            view_contacts(contacts_list)
        elif choice1 == "3":
            edit_contact(contacts_list)
        elif choice1 == "4":
            delete_contact(contacts_list)
        elif choice1 == "5":
            print("\nExiting Contact Manager. Goodbye!")
            break #The loop breaks and the program ends.
        elif choice1.isdigit():# If the user enters a number other than 1–5,this code block runs.
            choice=int(choice1)
            if choice<1 or choice>5:
             print("Invalid choice. Please enter a number between 1 and 5.")
        else:#If the user enters a letter instead of a number,the code under the else block runs.
            print("Invalid input. Please enter a number.")

def add_contact(contacts_list):
    """It adds a new contact by filling in the person's phone,email,country and name information based on the inputs.
    The process can be canceled at any step by typing ‘cancel’.
    For the phone number,it must be 11 digits long and all 11 digits must be numeric."""
    contact_keys=("name","phone","email","country")
    print(f"\n--- ADD NEW CONTACT(Type 'cancel' to return to menu)---")
    name = input("Enter Name (or 'cancel'): ").strip()
    if name=="cancel":
        print("Operation cancelled. Returning to main menu.")
        return
    if name.strip() == "":
        print("Error: Name cannot be empty. Operation cancelled.")
        return
    while True: #The loop continues until an 11-digit input consisting of only numbers is entered.
        phone = input("Enter Phone (11 digits, or 'cancel'): ").strip()
        if phone=="cancel":
            print("Operation cancelled. Returning to main menu.")
            return
        if phone.strip()=="":
            print("Error: Phone cannot be empty. Operation cancelled.")
            return
        if len(phone)==11 and phone.isdigit()==True:
         break
        else:
         print("Error: Phone number must be exactly 11 digits (no dashes or spaces).")
    email=input("Enter Email (or 'cancel'): ").strip()
    if email=="cancel":
        print("Operation cancelled. Returning to main menu.")
        return
    if email.strip()=="":
        print("Error: Email cannot be empty. Operation cancelled.")
        return
    country=input("Enter Country (or 'cancel'): ").strip()
    if country=="cancel":
        print("Operation cancelled. Returning to main menu.")
        return
    if country.strip()=="":
        print("Error: Country cannot be empty. Operation cancelled.")
        return
    #We create a dictionary for a person by matching the values received from the user (contact_values) with the contact keys (contact_keys).
    contact_dic=dict()
    contact_values=(name,phone,email,country)
    for i in range(len(contact_keys)):
        contact_dic[contact_keys[i]] = contact_values[i]
    contacts_list.append(contact_dic)
    print(f"\nSuccess: Contact '{name}' added.")
def view_contacts(contacts_list):
    """Displays the information(name, email, phone, country) of the saved contacts."""
    contact_keys=("name", "phone", "email", "country")
    #We dynamically prepare the header list using the keys in the contact_keys tuple.We add the 'Index' column at the beginning.
    contacts_list2=["Index"]
    for i in contact_keys:
        contacts_list2.append(i.capitalize())
    print("\n--- VIEW ALL CONTACTS  ---")
    if len(contacts_list) == 0:
        print("The contact list is currently empty.")
        return
    print("-" * 60)
    for a in contacts_list2:
        if a is not contacts_list2[-1]:
         deger=str(a)
         print(deger,end=" | ")
        else:
         deger=str(a)
         print(deger)
    print("-" * 60)
    sayac=1
    for i in contacts_list:#The loop runs for each person in the list
        if sayac==1:
            print(sayac,end=" | ")
        else:
         #It moves to the next line and prints the index number of the new row.
         print(str(sayac),end=" | " )

        #The person’s data is retrieved according to the order of the titles in the tuple and printed side by side in sequence.
        for a in contact_keys:
            if a is not contact_keys[-1]:
             b=i[a]
             print(b,end=" | ")
            else:
             b=i[a]
             print(b)
        sayac+=1
    print("-" * 60)
def edit_contact(contacts_list):
    """
    It updates the information of the person the user wants based on the user's input.
    The user can return to the main menu at any step with the ‘cancel’ command.
    """
    print(f"\n--- EDIT CONTACT (Type 'cancel' to return to menu)---")
    editing=input("Enter part of the name to search (or 'cancel'):").strip()
    if editing=="cancel":
        print("Operation cancelled. Returning to main menu.")
        return
    asilkisi=None
    matches=[]
    for person in contacts_list:
        #It saves to the list the information of all people that match the entered input.
        if person["name"]==editing:
            matches.append(person)
    if len(matches)==0:
        print(f"No contacts found matching '{editing}'.")
    #If multiple matches are found,it asks the user to select a person to avoid confusion.
    elif len(matches)>1:
        print("\nMultiple matches found. Please select the number of the contact to modify:")
        sayac2=1
        for i in matches:
            print(f"[{sayac2}]  {i['name']}  ({i['phone']})")
            sayac2 += 1
        secilen=input("Enter selection number (or 'cancel'):  ").strip()
        if secilen=="cancel":
            print("Operation cancelled. Returning to main menu.")
            return
        if secilen.isdigit():
         if 0<int(secilen)<=len(matches):
            asilkisi=matches[int(secilen) - 1]#It converts the user’s selection into a list index.
         else:
            print(f"Error: Selection number must be between 0 and {len(matches)}.")
            return
    if len(matches)==1:
        asilkisi=matches[0]
    #If the person is selected,the editing part starts.
    if asilkisi is not None:
     print(f"\nEditing: {asilkisi['name']}")
     print("Available fields to edit: [1] Name [2] Phone [3] Email [4] Country ")
     print("Which field do you want to change?")
     print(f"1:Name(Current: {asilkisi['name']})")
     print(f"2:Phone(Current: {asilkisi['phone']})")
     print(f"3:Email(Current: {asilkisi['email']})")
     print(f"4:Country(Current: {asilkisi['country']})")
     #The user selects the part they want to edit and is prompted until a valid selection is made.
     #They can return to the menu by typing ‘cancel’.
     while True:
         editing2 =input("Enter the number of the field to edit (1-4, or 'cancel'):").strip()
         if editing2 not in ["cancel","1","2","3","4"]:
           print("\nInvalid input.Please enter 'cancel' or 1,2,3,4 ")
         else:
             break
     if editing2=="cancel":
                print("Operation cancelled. Returning to main menu.")
                return
     if editing2=="1":
                new_name=input("Enter NEW Name ( or 'cancel'):").strip()
                if new_name=="cancel":
                    print("Update cancelled. Returning to main menu.")
                    return
                else:
                 old_name=asilkisi['name']
                 asilkisi['name']=new_name
                print(f"\nSUCCESS:'{old_name}' name updated to '{new_name}'.")
     if editing2=="2":
            editing3=input("Enter NEW Phone (11 digits, or 'cancel'):").strip()
            if editing3=="cancel":
                print("Update cancelled. Returning to main menu.")
                return
            if editing3.strip() == "":
                print("Error: Phone cannot be empty.Operation cancelled.")
                return
            #If the input is 11 digits long and consists of numbers,it updates the phone number.
            if len(editing3) == 11 and editing3.isdigit() == True:
                asilkisi["phone"] = editing3
                print(f"\nSUCCESS: '{asilkisi['name']}' phone updated to '{editing3}'.")
            else:
                print("Error: Phone number must be exactly 11 digits (no dashes or spaces).")
     if editing2=="3":
            editing4=input("Enter NEW Email (or 'cancel'):").strip()
            if editing4.strip() == "":
                print("Error: Email cannot be empty.Operation cancelled.")
                return
            if editing4=="cancel":
                print("Update cancelled. Returning to main menu.")
                return
            else:
                asilkisi["email"]=editing4
                print(f"\nSUCCESS:'{asilkisi['name']}' email updated to '{editing4}'.")
     if editing2=="4":
            editing5=input("Enter NEW Country (or 'cancel'):").strip()
            if editing5.strip() == "":
                print("Error: Country cannot be empty.Operation cancelled.")
                return
            if editing5=="cancel":
                print("Update cancelled. Returning to main menu.")
                return
            else:
                asilkisi["country"]=editing5
                print(f"\nSUCCESS: '{asilkisi['name']}' country updated to '{editing5}'.")

def delete_contact(contacts_list):
     """It allows the user to delete the desired person.
    It asks for the user’s confirmation before deleting,or they can cancel."""
     print("\n--- DELETE CONTACT ---")
     delete1=input("Enter part of the name to delete:")
     asilkisi = None
     matches = []
     #It saves to the list the information of all people that match the entered input.
     for person in contacts_list:
         if person["name"] ==delete1:
             matches.append(person)
     if len(matches) == 0:
         print(f"No contacts found matching '{delete1}'.")
     #If there is more than one match,it asks the user to select one of the matches.
     elif len(matches) > 1:
         print("Multiple matches found. Please select the number of the contact to modify:")
         sayac2 = 1
         for i in matches:
             print(f"[{sayac2}]  {i['name']}  {i['phone']}")
             sayac2 += 1
         secilen = int(input("Enter number of contact to delete, or type 0 to cancel:  "))
         if secilen ==0:
             print("Operation cancelled. Returning to main menu.")
             return
         if 0 < int(secilen) <= len(matches):
            asilkisi = matches[int(secilen) - 1]
            print(f"Selected for deletion: {asilkisi['name']}")
         else:
            print(f"Error:Number must be between 0 and {len(matches)}.")
            return
     if len(matches) == 1:
         asilkisi = matches[0]
     if asilkisi is not None:
         print(f"\nWARNING: You are about to delete '{asilkisi['name']}'.")
         print(f"Are you sure you want to delete this contact ? (yes/no):")
         sure1 = input()
         if sure1 == "no":
             print("Deletion cancelled.")
             return
         elif sure1 == "yes":
             print(f"SUCCESS: Contact '{asilkisi['name']}' has been deleted.")
             contacts_list.remove(asilkisi)
if __name__ == "__main__":
    import sys
    if len(sys.argv) > 1:
        input_file_path = sys.argv[1]
        try:
            sys.stdin = open(input_file_path, 'r')
        except FileNotFoundError:
            sys.exit(1)

    contacts_list = []
    run_manager(contacts_list)
    if len(sys.argv) > 1:
        sys.stdin.close()






