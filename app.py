# Try different delimiters
delimiters = [',', '\t', ';', '|', ' ']

for delim in delimiters:
    try:
        # Read with current delimiter
        df = pd.read_csv(io.StringIO(file_content), delimiter=delim)
        
        if len(df.columns) > 1:  # If we got multiple columns
            print(f"   ✓ Success with delimiter: '{repr(delim)}'")
            print(f"     Columns found: {len(df.columns)}")
            print(f"     First few columns: {list(df.columns[:5])}")
            break
    except:
        continue

# If still not working, try manual parsing
if 'df' not in locals():
    print("   ⚠️ Could not auto-detect format. Trying manual parsing...")
    
    # Split by lines
    lines = file_content.strip().split('\n')
    
    # Get header
    header = lines[0].split('\t') if '\t' in lines[0] else lines[0].split(',')
    
    # Parse data
    data = []
    for line in lines[1:]:
        if '\t' in line:
            data.append(line.split('\t'))
        elif ',' in line:
            data.append(line.split(','))
        else:
            # Try splitting by multiple spaces
            data.append([x.strip() for x in line.split() if x.strip()])
    
    df = pd.DataFrame(data, columns=header[:len(data[0])])

print(f"\n3. Dataset loaded!")
print(f"   Shape: {df.shape}")
print(f"   Columns: {list(df.columns)}")

# Show sample
print("\n4. Sample data (first 3 rows):")
print(df.head(3).to_string())

# Clean column names
df.columns = [col.strip().replace('"', '').replace("'", "") for col in df.columns]

print("\n5. Cleaned column names:")
for i, col in enumerate(df.columns):
    print(f"   {i+1}. {col}")

# Check for Gilgit data
print("\n6. Looking for Gilgit data...")
if 'district' in df.columns:
    gilgit_count = df[df['district'].str.contains('Gilgit', case=False, na=False)].shape[0]
    print(f"   Gilgit records found: {gilgit_count}")
else:
    print("   'district' column not found. Available columns:")
    for col in df.columns:
        print(f"   - {col}")

print("\n" + "="*60)
print("✅ FILE SUCCESSFULLY LOADED!")
print("="*60)

# Now you can continue with the crop recommendation...
