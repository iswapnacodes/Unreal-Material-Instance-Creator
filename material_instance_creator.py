import unreal


# Display popup message
def show_message(message):

    unreal.EditorDialog.show_message(
        "Material Instance Creator", message, unreal.AppMsgType.OK
    )


# Get selected material
def get_selected_material():

    selected_assets = unreal.EditorUtilityLibrary.get_selected_assets()

    if len(selected_assets) != 1:
        print("Please select exactly one material")
        show_message("Please select exactly one material")
        return None

    asset = selected_assets[0]

    if isinstance(asset, unreal.Material):
        return asset

    print("Selected asset is not a material")
    show_message("Selected asset is not a material")

    return None


# Generate material instance name
def generate_instance_name(material):

    name = material.get_name()

    if name.startswith("M_"):
        name = name[2:]

    return "MI_" + name


# Create material instance
def create_material_instance(material, instance_name):

    folder_path = unreal.EditorAssetLibrary.get_path_name_for_loaded_asset(material)
    folder_path = folder_path.rsplit("/", 1)[0]

    instance_path = folder_path + "/" + instance_name

    # Duplicate protection
    if unreal.EditorAssetLibrary.does_asset_exist(instance_path):

        message = f"Skipped: Material instance already exists.\n\n" f"{instance_name}"

        print(message)
        show_message(message)

        return None

    asset_tools = unreal.AssetToolsHelpers.get_asset_tools()

    factory = unreal.MaterialInstanceConstantFactoryNew()

    # Create material instance
    instance = asset_tools.create_asset(
        instance_name, folder_path, unreal.MaterialInstanceConstant, factory
    )

    # Assign parent material
    if instance is not None:

        unreal.MaterialEditingLibrary.set_material_instance_parent(instance, material)

        # Automatically save
        saved = unreal.EditorAssetLibrary.save_loaded_asset(instance)

        if saved:
            print("Material instance saved successfully")

        else:
            message = "Material instance created but could not be saved."
            print(message)
            show_message(message)

            return None

    else:
        print("Material instance creation failed")
        show_message("Material instance creation failed")

    return instance


# Main function
def run():

    print("Script started")

    material = get_selected_material()

    if material is not None:

        print("Selected material:", material.get_name())

        instance_name = generate_instance_name(material)

        print("Generated name:", instance_name)

        instance = create_material_instance(material, instance_name)

        if instance is not None:

            print("Material instance created successfully")
            print(instance.get_path_name())

            # Display success popup
            show_message(
                f"Material instance created and saved successfully!\n\n"
                f"Parent: {material.get_name()}\n"
                f"Instance: {instance.get_name()}"
            )


if __name__ == "__main__":
    run()
