import sys

def reverse(text):

    return text[::-1]

if __name__ == "__main__":
    
    try:
        if len(sys.argv) == 2:
        
            text = sys.argv[1]
        else:
            text = input("Enter String: ")

        
        reversed_text = reverse(text)
        print("Reversed string:", reverse(text))

    except ValueError:
        print("Invalid input")
        
