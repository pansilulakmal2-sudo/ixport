
import os

# Ensure all directories exist
api_dirs = [
    "/mnt/agents/output/global-export-connect/src/app/api/auth/me",
    "/mnt/agents/output/global-export-connect/src/app/api/auth/oauth",
    "/mnt/agents/output/global-export-connect/src/app/api/auth/2fa",
    "/mnt/agents/output/global-export-connect/src/app/api/users",
    "/mnt/agents/output/global-export-connect/src/app/api/products",
    "/mnt/agents/output/global-export-connect/src/app/api/orders",
    "/mnt/agents/output/global-export-connect/src/app/api/quotations",
    "/mnt/agents/output/global-export-connect/src/app/api/trade-leads",
    "/mnt/agents/output/global-export-connect/src/app/api/messages",
    "/mnt/agents/output/global-export-connect/src/app/api/meetings",
    "/mnt/agents/output/global-export-connect/src/app/api/shipping",
    "/mnt/agents/output/global-export-connect/src/app/api/payments",
    "/mnt/agents/output/global-export-connect/src/app/api/admin",
    "/mnt/agents/output/global-export-connect/src/app/api/search",
    "/mnt/agents/output/global-export-connect/src/app/api/ai",
    "/mnt/agents/output/global-export-connect/src/app/api/upload",
    "/mnt/agents/output/global-export-connect/src/app/api/notifications",
]

for d in api_dirs:
    os.makedirs(d, exist_ok=True)

print("✅ API directories created")
