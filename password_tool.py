import secrets
import string

def password_generator(length=12, use_lowercase=True, use_uppercase=True, use_numbers=True, use_special=True):
    if length < 1:
        raise ValueError('Length must be at least 1')

    char_sets = []
    if use_lowercase:
        char_sets.append(string.ascii_lowercase)
    if use_uppercase:
        char_sets.append(string.ascii_uppercase)
    if use_numbers:
        char_sets.append(string.digits)
    if use_special:
        char_sets.append(string.punctuation)

    if not char_sets:
        raise ValueError('At least one character type must be enabled')


    if length < len(char_sets):
        raise ValueError(f'Length must be at least {len(char_sets)} to include all selected character sets.')

    all_chars = ''.join(char_sets)


    password_chars = [secrets.choice(chars) for chars in char_sets]


    while len(password_chars) < length:
        password_chars.append(secrets.choice(all_chars))


    for i in range(len(password_chars) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        password_chars[i], password_chars[j] = password_chars[j], password_chars[i]

    return ''.join(password_chars)


def password_checker(password):
    """Evaluate password strength and return structured feedback."""
    feedback = {
        'strength': 'Weak',
        'score': 0,
        'issues': []
    }
    

    if len(password) >= 8:
        feedback['score'] += 1
    else:
        feedback['issues'].append('Password must be at least 8 characters long')
    
    if len(password) >= 12:
        feedback['score'] += 1

    if any(c in string.ascii_lowercase for c in password):
        feedback['score'] += 1
    else:
        feedback['issues'].append('Add lowercase letters')
    

    if any(c in string.ascii_uppercase for c in password):
        feedback['score'] += 1
    else:
        feedback['issues'].append('Add uppercase letters')
    

    if any(c in string.digits for c in password):
        feedback['score'] += 1
    else:
        feedback['issues'].append('Add digits')
    

    if any(c in string.punctuation for c in password):
        feedback['score'] += 1
    else:
        feedback['issues'].append('Add special characters')
    

    if feedback['score'] <= 2:
        feedback['strength'] = 'Weak'
    elif feedback['score'] <= 4:
        feedback['strength'] = 'Moderate'
    else:
        feedback['strength'] = 'Strong'
    
    return feedback


def main():
    while True:
        print("\n" + "="*50)
        print("PASSWORD TOOL MENU")
        print("="*50)
        print("1. Generate Password")
        print("2. Evaluate Password")
        print("3. Exit")
        print("="*50)
        
        choice = input("Enter your choice (1-3): ").strip()
        
        if choice == '1':
            print("\n--- Generate Password ---")
            

            while True:
                try:
                    length_input = input("Enter password length (default 12): ").strip()
                    length = int(length_input or "12")
                    break
                except ValueError:
                    print("Invalid input! Please enter a valid integer number for the length.")

            use_lower = input("Include lowercase letters? (y/n, default y): ").lower() != 'n'
            use_upper = input("Include uppercase letters? (y/n, default y): ").lower() != 'n'
            use_nums = input("Include numbers? (y/n, default y): ").lower() != 'n'
            use_spec = input("Include special characters? (y/n, default y): ").lower() != 'n'
            
            try:
                password = password_generator(length=length, use_lowercase=use_lower, 
                                            use_uppercase=use_upper, use_numbers=use_nums, 
                                            use_special=use_spec)
                print(f"\nGenerated Password: {password}")
            except ValueError as e:
                print(f"\nGeneration Error: {e}")
        
        elif choice == '2':
            print("\n--- Evaluate Password ---")
            password = input("Enter the password to evaluate: ")
            analysis = password_checker(password)
            print(f"\nPassword Strength: {analysis['strength']}")
            print(f"Score: {analysis['score']}/6")
            if analysis['issues']:
                print("Issues:")
                for issue in analysis['issues']:
                    print(f"  - {issue}")
            else:
                print("No issues found! Great job.")
        
        elif choice == '3':
            print("Goodbye!")
            break
        
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()