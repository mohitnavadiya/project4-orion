# backend/routes/test_user.py

from datetime import datetime
import uuid
from backend.uploaded_files.player_tracking_service.model import SessionLocal
from backend.uploaded_files.player_tracking_service.schemas import UserCreate
from backend.uploaded_files.player_tracking_service.crud_user import create_user, get_user_by_email, verify_user

db = SessionLocal()

# Test Data
user_data = UserCreate(
    id=str(uuid.uuid4()),
    name="Mohit",
    email="mohit2@example.com",
    password="securepassword",
    created_at=datetime.utcnow(),
    team="Redbacks"
)

# ✅ Create user
print("🧪 Creating user...")
user = create_user(db, user_data)
print("✅ User created or already existed:", user.email)

# ✅ Fetch user
print("🔍 Fetching user...")
fetched_user = get_user_by_email(db, "mohit2@example.com")
if fetched_user:
    print("✅ User fetched:", fetched_user.name, "| Team:", fetched_user.team)
else:
    print("❌ User not found")

# ✅ Verify correct password
print("🔐 Verifying correct password...")
if verify_user(db, "mohit2@example.com", "securepassword"):
    print("✅ Password verification passed")
else:
    print("❌ Password verification failed")

# ❌ Verify wrong password
print("🔐 Verifying wrong password...")
if verify_user(db, "mohit2@example.com", "wrongpassword"):
    print("❌ Incorrectly passed with wrong password")
else:
    print("✅ Correctly failed password verification")
