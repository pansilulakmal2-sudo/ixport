
import os

# Create the complete folder structure
folders = [
    # Root config
    "global-export-connect",
    "global-export-connect/prisma",
    "global-export-connect/prisma/migrations",
    "global-export-connect/src",
    
    # Frontend (Next.js App Router)
    "global-export-connect/src/app",
    "global-export-connect/src/app/(auth)",
    "global-export-connect/src/app/(auth)/login",
    "global-export-connect/src/app/(auth)/register",
    "global-export-connect/src/app/(auth)/forgot-password",
    "global-export-connect/src/app/(auth)/reset-password",
    "global-export-connect/src/app/(auth)/verify-email",
    "global-export-connect/src/app/(auth)/two-factor",
    "global-export-connect/src/app/(landing)",
    "global-export-connect/src/app/(landing)/page",
    "global-export-connect/src/app/(landing)/about",
    "global-export-connect/src/app/(landing)/contact",
    "global-export-connect/src/app/(landing)/pricing",
    "global-export-connect/src/app/(landing)/blog",
    "global-export-connect/src/app/(landing)/news",
    "global-export-connect/src/app/(landing)/events",
    "global-export-connect/src/app/(landing)/success-stories",
    "global-export-connect/src/app/(landing)/suppliers",
    "global-export-connect/src/app/(landing)/products",
    "global-export-connect/src/app/(landing)/trade-leads",
    "global-export-connect/src/app/(dashboard)/exporter",
    "global-export-connect/src/app/(dashboard)/exporter/dashboard",
    "global-export-connect/src/app/(dashboard)/exporter/products",
    "global-export-connect/src/app/(dashboard)/exporter/inventory",
    "global-export-connect/src/app/(dashboard)/exporter/orders",
    "global-export-connect/src/app/(dashboard)/exporter/invoices",
    "global-export-connect/src/app/(dashboard)/exporter/analytics",
    "global-export-connect/src/app/(dashboard)/exporter/profile",
    "global-export-connect/src/app/(dashboard)/exporter/quotations",
    "global-export-connect/src/app/(dashboard)/exporter/trade-leads",
    "global-export-connect/src/app/(dashboard)/exporter/chat",
    "global-export-connect/src/app/(dashboard)/exporter/meetings",
    "global-export-connect/src/app/(dashboard)/exporter/documents",
    "global-export-connect/src/app/(dashboard)/exporter/shipping",
    "global-export-connect/src/app/(dashboard)/exporter/subscription",
    "global-export-connect/src/app/(dashboard)/buyer",
    "global-export-connect/src/app/(dashboard)/buyer/dashboard",
    "global-export-connect/src/app/(dashboard)/buyer/search",
    "global-export-connect/src/app/(dashboard)/buyer/favorites",
    "global-export-connect/src/app/(dashboard)/buyer/quotations",
    "global-export-connect/src/app/(dashboard)/buyer/orders",
    "global-export-connect/src/app/(dashboard)/buyer/messages",
    "global-export-connect/src/app/(dashboard)/buyer/meetings",
    "global-export-connect/src/app/(dashboard)/buyer/profile",
    "global-export-connect/src/app/(dashboard)/admin",
    "global-export-connect/src/app/(dashboard)/admin/dashboard",
    "global-export-connect/src/app/(dashboard)/admin/users",
    "global-export-connect/src/app/(dashboard)/admin/exporters",
    "global-export-connect/src/app/(dashboard)/admin/buyers",
    "global-export-connect/src/app/(dashboard)/admin/moderators",
    "global-export-connect/src/app/(dashboard)/admin/products",
    "global-export-connect/src/app/(dashboard)/admin/orders",
    "global-export-connect/src/app/(dashboard)/admin/revenue",
    "global-export-connect/src/app/(dashboard)/admin/subscriptions",
    "global-export-connect/src/app/(dashboard)/admin/reports",
    "global-export-connect/src/app/(dashboard)/admin/trade-leads",
    "global-export-connect/src/app/(dashboard)/admin/categories",
    "global-export-connect/src/app/(dashboard)/admin/countries",
    "global-export-connect/src/app/(dashboard)/admin/blogs",
    "global-export-connect/src/app/(dashboard)/admin/news",
    "global-export-connect/src/app/(dashboard)/admin/events",
    "global-export-connect/src/app/(dashboard)/admin/ads",
    "global-export-connect/src/app/(dashboard)/admin/verification",
    "global-export-connect/src/app/(dashboard)/admin/support",
    "global-export-connect/src/app/(dashboard)/admin/analytics",
    "global-export-connect/src/app/(dashboard)/admin/settings",
    "global-export-connect/src/app/api",
    "global-export-connect/src/app/api/auth",
    "global-export-connect/src/app/api/auth/login",
    "global-export-connect/src/app/api/auth/register",
    "global-export-connect/src/app/api/auth/refresh",
    "global-export-connect/src/app/api/auth/logout",
    "global-export-connect/src/app/api/auth/oauth",
    "global-export-connect/src/app/api/auth/2fa",
    "global-export-connect/src/app/api/users",
    "global-export-connect/src/app/api/products",
    "global-export-connect/src/app/api/orders",
    "global-export-connect/src/app/api/quotations",
    "global-export-connect/src/app/api/trade-leads",
    "global-export-connect/src/app/api/messages",
    "global-export-connect/src/app/api/meetings",
    "global-export-connect/src/app/api/shipping",
    "global-export-connect/src/app/api/payments",
    "global-export-connect/src/app/api/admin",
    "global-export-connect/src/app/api/search",
    "global-export-connect/src/app/api/ai",
    "global-export-connect/src/app/api/upload",
    "global-export-connect/src/app/api/notifications",
    
    # Components
    "global-export-connect/src/components",
    "global-export-connect/src/components/ui",
    "global-export-connect/src/components/layout",
    "global-export-connect/src/components/landing",
    "global-export-connect/src/components/dashboard",
    "global-export-connect/src/components/forms",
    "global-export-connect/src/components/charts",
    "global-export-connect/src/components/chat",
    "global-export-connect/src/components/search",
    "global-export-connect/src/components/product",
    "global-export-connect/src/components/payment",
    
    # Hooks
    "global-export-connect/src/hooks",
    
    # Lib
    "global-export-connect/src/lib",
    "global-export-connect/src/lib/auth",
    "global-export-connect/src/lib/db",
    "global-export-connect/src/lib/utils",
    "global-export-connect/src/lib/ai",
    "global-export-connect/src/lib/payments",
    "global-export-connect/src/lib/shipping",
    
    # Types
    "global-export-connect/src/types",
    
    # Styles
    "global-export-connect/src/styles",
    
    # Public
    "global-export-connect/public",
    "global-export-connect/public/images",
    "global-export-connect/public/icons",
    "global-export-connect/public/locales",
    
    # Backend (Express API)
    "global-export-connect/server",
    "global-export-connect/server/src",
    "global-export-connect/server/src/routes",
    "global-export-connect/server/src/controllers",
    "global-export-connect/server/src/middleware",
    "global-export-connect/server/src/services",
    "global-export-connect/server/src/utils",
    "global-export-connect/server/src/config",
    "global-export-connect/server/src/socket",
    
    # Docker & Deploy
    "global-export-connect/docker",
    "global-export-connect/.github",
    "global-export-connect/.github/workflows",
    "global-export-connect/nginx",
    "global-export-connect/docs",
]

base = "/mnt/agents/output/"
for folder in folders:
    os.makedirs(base + folder, exist_ok=True)

print("✅ Folder structure created successfully!")
print(f"Total folders: {len(folders)}")
