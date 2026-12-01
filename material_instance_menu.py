import unreal


def register_menu():

    menus = unreal.ToolMenus.get()

    menu_name = "ContentBrowser.AssetContextMenu.Material"

    menu = menus.extend_menu(menu_name)

    # Create custom menu entry
    entry = unreal.ToolMenuEntry(
        name="AutoCreateMaterialInstance", type=unreal.MultiBlockType.MENU_ENTRY
    )

    # Set display name
    entry.set_label("Create Material Instance (Auto Rename)")

    # Set tooltip
    entry.set_tool_tip("Create a material instance with MI_ prefix")

    # Connect backend Python script
    entry.set_string_command(
        unreal.ToolMenuStringCommandType.PYTHON,
        "",
        "import material_instance_creator; material_instance_creator.run()",
    )

    # Add entry to menu
    menu.add_menu_entry("MaterialActions", entry)

    # Refresh editor menus
    menus.refresh_all_widgets()

    print("Custom menu registered successfully")


register_menu()
