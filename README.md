# Unreal Material Instance Creator

A Python-based automation tool developed in Unreal Engine 5.5 to simplify material instance creation and maintain consistent naming conventions through a custom right-click menu.

## Features

- Creates a material instance from a selected material.
- Automatically adds the MI_ naming prefix.
- Automatically assigns the parent material.
- Creates and saves the instance in the same folder.
- Prevents accidental asset overwriting.
- Displays popup notifications.
- Supports automatic menu registration on editor startup.

## Screenshots

### Custom Right-Click Menu

Creates a material instance directly from the Content Browser using a custom menu option.

![Context Menu](ContextMenu.png)

### Successful Material Instance Creation

Displays a confirmation message with the parent material and generated instance name.

![Success](Success.png)

### Automatically Named Material Instance

Creates a material instance with the MI_ naming convention.

![Created Instance](CreatedInstance.png)

## Development Roadmap

### Stage 1 — Completed

Automated material instance creation with consistent naming, parent assignment, custom right-click menu integration and automatic asset saving.

### Stage 2 — Planned

Support for creating multiple material instances from the same parent material with user-defined names and automatic MI_ prefix assignment.

## Tools Used

- Unreal Engine 5.5
- Python
- Unreal Python API
- ToolMenus API
- VS Code

## Objective

To reduce repetitive manual tasks, maintain consistent asset naming conventions and improve artist workflows through Unreal Engine Python automation.
