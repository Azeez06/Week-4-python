def main():
    
    filename = input("Enter the filename to read: ")

    try:
        
        with open(filename, "r") as infile:
            content = infile.read()

        
        modified_content = content.upper()

      
        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("✅ File processed successfully. Modified content written to 'output.txt'.")

    except FileNotFoundError:
        print("❌ Error: The file does not exist.")
    except PermissionError:
        print("❌ Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"❌ An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
