import frappe
import requests
import os
import time

def download_attachments():
    live_url = "https://apcv14.etoserp.com"
    usr = "malikshahzada48@gmail.com"
    pwd = "328@328"
    dest_dir = frappe.get_site_path("public", "files")
    
    session = requests.Session()
    session.post(f"{live_url}/api/method/login", data={"usr": usr, "pwd": pwd})
    
    # Batching: Sirf wahi files uthayein jo abhi tak download nahi huyi
    files = frappe.get_all("File", fields=["file_name", "file_url"], filters={"is_folder": 0})
    
    print(f"Total files in DB: {len(files)}")
    
    for count, f in enumerate(files):
        if f.file_url and f.file_url.startswith("/files/"):
            save_path = os.path.join(dest_dir, f.file_name)
            
            if not os.path.exists(save_path):
                try:
                    response = session.get(f"{live_url}{f.file_url}")
                    if response.status_code == 200:
                        with open(save_path, "wb") as file:
                            file.write(response.content)
                        print(f"[{count}] Downloaded: {f.file_name}")
                        # Server ko saans lene ka waqt dein
                        time.sleep(0.3) 
                except Exception as e:
                    print(f"Error on {f.file_name}: {e}")