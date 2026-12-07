import ifcopenshell

# Step 3: Load the IFC file and print its schema (IFC version)
ifc_file = ifcopenshell.open("AC20-FZK-Haus.ifc")
print("IFC file loaded:", ifc_file.schema)

# Step 9 (Stretch Goal): Get and print the project name
projects = ifc_file.by_type("IfcProject")
if projects:
    print("Project Name:", projects[0].Name)
else:
    print("No IfcProject found.")

# Step 4: Find all IfcStair elements and print names and ids
stairs = ifc_file.by_type("IfcStair")
print()
print("Number of stairs:", len(stairs))
for stair in stairs:
    print(stair.GlobalId, stair.Name)

# Step 5 + 6: Find all IfcSlab elements, rename them, and print names and ids
slabs = ifc_file.by_type("IfcSlab")
print("Number of slabs:", len(slabs))
for i, slab in enumerate(slabs, 1):
    slab.Name = f"Renamed_Slab_{i}"
    print(f"Updated slab: {slab.GlobalId} -> {slab.Name}")

# Step 7: Print the building storeys (name and elevation)
print()
print("Spatial Structure:")
for storey in ifc_file.by_type("IfcBuildingStorey"):
    print("Storey", storey.Name, "Elevation", storey.Elevation)

# Step 8: Use a loop to print all unique element types in the file
print()
types = set()
for element in ifc_file:
    types.add(element.is_a())
print("Object types in file:", types)

# Step 10: Save the updated IFC file
output_name = "AC20-FZK-Haus_renamed.ifc"
ifc_file.write(output_name)
print()
print("Saved renamed slabs to:", output_name)
