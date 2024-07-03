#!/usr/bin/python3

import os
import shutil

def get_user_input():
    container_name = input("Enter the name of the Container/Image: ")
    dockerfiles = [f for f in os.listdir('templates') if f.startswith('Dockerfile')]
    print("Available Dockerfiles:")
    for i, dockerfile in enumerate(dockerfiles, 1):
        print(f"{i}. {dockerfile}")
    dockerfile_choice = int(input("Choose the Dockerfile number: ")) - 1
    chosen_dockerfile = dockerfiles[dockerfile_choice]
    return container_name, chosen_dockerfile

def replace_placeholders(container_name, dockerfile_name, template_path, target_path):
    with open(template_path, 'r') as template_file:
        content = template_file.read()
    
    content = content.replace("#Dev-Container#", container_name)
    content = content.replace("#Dockerfile#", dockerfile_name)
    
    with open(target_path, 'w') as target_file:
        target_file.write(content)

def copy_files(container_name, chosen_dockerfile):
    if not os.path.exists('target'):
        os.makedirs('target')
    
    target_devcontainer_path = os.path.join('target', 'devcontainer.json')
    target_dockerfile_path = os.path.join('target', 'Dockerfile')
    
    replace_placeholders(container_name, chosen_dockerfile, 'templates/devcontainer.json.template', target_devcontainer_path)
    shutil.copy(os.path.join('templates', chosen_dockerfile), target_dockerfile_path)

def main():
    container_name, chosen_dockerfile = get_user_input()
    copy_files(container_name, chosen_dockerfile)
    print(f"Files have been copied and placeholders replaced successfully. Check the 'target' directory.")

if __name__ == "__main__":
    main()
