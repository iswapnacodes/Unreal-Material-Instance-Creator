# Unreal Material Instance Creator — Stage 1

A Python-based automation tool developed in Unreal Engine 5.5 to simplify material instance creation and automatic naming through a custom Content Browser right-click menu.

## Features

- Creates a material instance from a selected material.
- Automatically adds the MI_ naming prefix.
- Automatically assigns the parent material.
- Creates and saves the instance in the same folder.
- Prevents duplicate asset creation.
- Displays success, warning and failure popups.
- Supports automatic menu registration on editor startup.

## Screenshots

### Custom Right-Click Menu

Custom menu option to create a material instance with automatic naming.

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

## Development Roadmap

### Stage 1 — Completed

- Automated material instance creation and naming.
- Parent material assignment.
- Custom right-click menu integration.
- Duplicate protection.
- Automatic asset saving.
- Popup notifications.

### Stage 2 — Planned

- Option to create additional material instances from the same parent material.
- Confirmation popup when a material instance already exists.
- User-defined material instance names.
- Automatic MI_ prefix for custom names.
- Custom name validation and duplicate protection.

## Tools Used

- Unreal Engine 5.5
- Python
- Unreal Python API
- ToolMenus API
- VS Code

## Objective

To automate repetitive material creation tasks, maintain consistent asset naming conventions and improve artist workflows through Unreal Engine Python automation.
