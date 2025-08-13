# Cerberus Setup Wizard - WIP

## this is the setup script for Cerberus, a Python-based application for managing and monitoring systems
## it will guide the user through the installation process via a command-line interface (CLI)
# - including checking for dependencies and installing them if necessary
# - setting up saved file directory for cerberus files (installation directory)
#   - Server Profiles as .env files and selection of the server profile
#   - Discord Bot Settings
# - setting up the environment
# - providing a summary of the setup
# - Uninstall option

import os
import sys
import subprocess
import shutil

# Define the path for the environment file
dir_path = os.getcwd()
env_file_path = os.path.join(dir_path, 'server_profile.env')

#Initial Wizard Start Menu
def startmenu():
    print("Welcome to the Cerberus Install Wizard!")
    print("Please follow the instructions to set up your Cerberus environment.\n")
    print("1 - Server Profiles")
    print("2 - Install/Setup")
    print("3 - Uninstall")
    print("4 - Exit\n")
    choice = get_user_input("Please enter your choice (1-4): ", ['1', '2', '3', '4'])
    if choice == '1':
        server_profiles()
    elif choice == '2':
        install_cerberus()
    elif choice == '3':
        uninstall_cerberus()
    elif choice == '4':
        sys.exit("Exiting the setup wizard.")

def get_user_input(prompt, valid_choices=None):
    while True:
        choice = input(prompt).strip()
        if not valid_choices or choice in valid_choices:
            return choice
        print("Invalid choice. Please try again.")

def server_profiles():
    print("Server Profiles Setup")
    print("This section allows you to set up server profiles for Cerberus.")
    
    # Here you can implement the logic to create or select server profiles
    # For now, we will just simulate this with a placeholder
    profile_name = input("Enter the name for your server profile: ")
    
    # Save the profile name in an environment file or similar
    with open(os.path.join(dir_path, 'server_profile.env'), 'w') as f:
        f.write(f"SERVER_PROFILE={profile_name}\n")
    
    print(f"Server profile '{profile_name}' has been created.")
    startmenu()
    

def install_cerberus():
    print("Starting Cerberus installation...")
    
    # Check for dependencies
    check_dependencies()
    
    # Set up the directory for saving files
    global dir_path
    dir_path = directory_setup()
    
    print(f"Cerberus will be installed in: {dir_path}")
    
    # Additional setup steps can be added here
    
    print("Cerberus installation completed successfully.")


def check_dependencies():
    print("Checking for required dependencies...")
    dependencies = ['python3', 'pip']
    missing_deps = []

    for dep in dependencies:
        if shutil.which(dep) is None:
            missing_deps.append(dep)

    # For Python packages
    try:
        import discord
    except ImportError:
        missing_deps.append('discord.py')

    if missing_deps:
        print(f"Missing dependencies: {', '.join(missing_deps)}")
        choice = get_user_input("Would you like to install them now? (yes/no): ", ['yes', 'no']).lower()
        if choice == 'yes':
            for dep in missing_deps:
                if dep == 'discord.py':
                    subprocess.check_call([sys.executable, '-m', 'pip', 'install', 'discord.py'])
                else:
                    print(f"Please install '{dep}' manually.")
        else:
            print("Exiting setup due to missing dependencies.")
            sys.exit(1)
    else:
        print("All dependencies are installed.")

def directory_setup():
    print("Setting up file location directory...")
    dir_path = input("Enter the path where you want to install files (default is current directory): ").strip()
    if not dir_path:
        dir_path = os.getcwd()
    try:
        os.makedirs(dir_path, exist_ok=True)
    except Exception as e:
        print(f"Failed to create directory: {e}")
        sys.exit(1)
    print(f"Files will be saved in: {dir_path}")
    return dir_path


if __name__ == "__main__":
    startmenu()







