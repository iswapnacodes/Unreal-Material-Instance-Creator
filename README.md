# Unreal Material Instance Creator

A Python-based automation tool developed in Unreal Engine 5.5 to create material instances with automatic naming through a custom right-click menu.

## Features

- Creates a material instance from a selected material.
- Automatically adds the MI_ prefix.
- Automatically assigns the parent material.
- Creates and saves the instance in the same folder.
- Prevents duplicate asset creation.
- Displays success and warning popups.
- Supports automatic menu registration on editor startup.

## Screenshots

### Custom Right-Click Menu

Custom option to create a material instance with automatic naming.

![Context Menu](ContextMenu.png)

### Success Popup

Displays a confirmation message with the parent material and generated instance name.

![Success](Success.png)

### Created Material Instance

Automatically creates MI_Wood_Walnut1 from M_Wood_Walnut1.

![Created Instance](CreatedInstance.png)

### Duplicate Protection

Displays a warning when the material instance already exists.

![Duplicate Warning](DuplicateWarning.png)

## Tools Used

- Unreal Engine 5.5
- Python
- Unreal Python API
- VS Code

## Objective

To automate repetitive material creation tasks, maintain consistent naming conventions and improve artist workflows.

