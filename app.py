
# --- APP CONFIG ---
st.set_page_config(page_title="Milk Delivery App", layout="centered")

# Data File (Local storage for simplicity, for cloud use Google Sheets integration)
DB_FILE = "milk_data.csv"

# Load existing data or create new
if os.path.exists(DB_FILE):
    df = pd.read_csv(DB_FILE)
else:
    df = pd.DataFrame(columns=["Date", "Customer_Name", "Liters"])

# --- APP TITLE ---
st.title("🥛 Daily Milk Diary")
st.write("Apna daily milk entry yahan karein.")

# --- TABS FOR CUSTOMER AND OWNER ---
tab1, tab2 = st.tabs(["Customer Entry", "Owner Dashboard (Admin)"])

# --- TAB 1: CUSTOMER SECTION ---
with tab1:
    st.subheader("Grahak ki Entry")
    
    # 30-60 Customers ki list yahan update karein
    customers = [f"Customer {i}" for i in range(1, 61)] 
    # Example: ["Amit", "Suresh", "Ramesh", ...]

    with st.form("milk_form", clear_on_submit=True):
        name = st.selectbox("Apna Naam Chunein", customers)
        liters = st.number_input("Kitna Liter?", min_value=0.0, max_value=20.0, step=0.5, value=1.0)
        entry_date = st.date_input("Tareekh", date.today())
        
        submitted = st.form_submit_button("Data Save Karein")
        
        if submitted:
            new_data = pd.DataFrame([[entry_date, name, liters]], columns=["Date", "Customer_Name", "Liters"])
            df = pd.concat([df, new_data], ignore_index=True)
            df.to_csv(DB_FILE, index=False)
            st.success(f"Dhanyawad {name}! {liters}L record ho gaya hai.")

# --- TAB 2: OWNER SECTION ---
with tab2:
    st.subheader("Sirf Malik ke liye")
    password = st.text_input("Admin Password daalein", type="password")
    
    if password == "milk123":  # Aap apna password yahan badal sakte hain
        st.write("### Sabhi Customers ka Record")
        
        if not df.empty:
            # Filter by date
            search_date = st.date_input("Filter by Date", date.today())
            filtered_df = df[df['Date'] == str(search_date)]
            
            st.dataframe(filtered_df, use_container_width=True)
            
            # Total Milk Today
            total = filtered_df['Liters'].sum()
            st.metric("Aaj ka Total Milk", f"{total} Liters")
            
            # Download CSV
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button("Full Report Download Karein", data=csv, file_name="milk_report.csv", mime="text/csv")
        else:
            st.info("Abhi tak koi data nahi hai.")
    elif password:
        st.error("Galat Password!")
