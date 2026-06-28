from user_manager import *
from data_processor import *

def main():
    print("Starting temp-repo application...")
    mgr = userManager("postgres://localhost:5432/db")
    mgr.AddUser("Alice", 25)
    mgr.AddUser("Bob", 17)
    
    val = mgr.PROCESS_ALL_DATA()
    print("Processed result:", val)

if __name__ == "__main__":
    main()
