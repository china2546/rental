import requests
import json

# --- ⚙️ ตั้งค่า (แก้ตรงนี้ครั้งเดียว) ---
API_KEY = "TFQ5uPJtJ711CNTRL"  # ใส่ Key ที่ได้มา
TAILNET = "duodoocom@gmail.com"                 # ใส่ชื่อ Tailnet ของคุณ
# --------------------------------------

BASE_URL = f"https://api.tailscale.com/api/v2/tailnet/{TAILNET}/acl"
HEADERS = {"Authorization": f"Bearer {API_KEY}"}

def get_acl():
    """ดึงไฟล์ ACL ปัจจุบันมาจาก Tailscale"""
    response = requests.get(BASE_URL, headers=HEADERS)
    if response.status_code == 200:
        return response.json()
    else:
        print(f"❌ Error fetching ACL: {response.text}")
        return None

def update_acl(new_acl):
    """ส่งไฟล์ ACL ที่แก้แล้วกลับไป"""
    response = requests.post(BASE_URL, headers=HEADERS, json=new_acl)
    if response.status_code == 200:
        print("✅ อัปเดตสิทธิ์เรียบร้อย! ลูกค้าใช้งานได้ทันที")
    else:
        print(f"❌ Error updating ACL: {response.text}")

def add_customer_access(email, machine_tag):
    acl_data = get_acl()
    if not acl_data: return

    # สร้างกฎใหม่
    new_rule = {
        "action": "accept",
        "src": [email],           # อีเมลลูกค้า
        "dst": [f"{machine_tag}:*"] # เข้าได้เฉพาะเครื่องนี้ ทุกพอร์ต
    }

    # ตรวจสอบว่ามี key 'acls' หรือยัง
    if "acls" not in acl_data:
        acl_data["acls"] = []

    # เพิ่มกฎเข้าไป
    acl_data["acls"].append(new_rule)
    
    print(f"กำลังเพิ่มสิทธิ์ให้: {email} เข้าใช้เครื่อง {machine_tag}...")
    update_acl(acl_data)

def main():
    print("=== โปรแกรมจัดการร้านเช่าคอม (Tailscale) ===")
    print("1. เพิ่มลูกค้าใหม่ (Add Customer)")
    choice = input("เลือกเมนู (1): ")

    if choice == "1":
        email = input("กรอกอีเมลลูกค้า: ").strip()
        pc_num = input("ลูกค้าเช่าเครื่องเบอร์ไหน (เช่น 01, 05): ").strip()
        
        # แปลงเบอร์เครื่องเป็น Tag (เช่น 01 -> tag:pc01)
        # ต้องมั่นใจว่าคุณติด Tag ใน Console ไว้แล้วนะ!
        tag = f"tag:pc{pc_num}" 
        
        add_customer_access(email, tag)
    else:
        print("ออกจากโปรแกรม")

if __name__ == "__main__":
    main()