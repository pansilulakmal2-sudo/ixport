
# 4. Core Library Files - Prisma Client, Auth, Utilities

# Prisma singleton
prisma_client = '''import { PrismaClient } from '@prisma/client';

const globalForPrisma = globalThis as unknown as {
  prisma: PrismaClient | undefined;
};

const prisma = globalForPrisma.prisma ?? new PrismaClient({
  log: process.env.NODE_ENV === 'development' ? ['query', 'error', 'warn'] : ['error'],
});

if (process.env.NODE_ENV !== 'production') globalForPrisma.prisma = prisma;

export default prisma;
'''

with open("/mnt/agents/output/global-export-connect/src/lib/db/prisma.ts", "w") as f:
    f.write(prisma_client)

# Auth utilities
auth_utils = '''import { SignJWT, jwtVerify } from 'jose';
import bcrypt from 'bcryptjs';
import { cookies } from 'next/headers';
import { redirect } from 'next/navigation';
import { cache } from 'react';
import prisma from './prisma';

const JWT_SECRET = new TextEncoder().encode(process.env.JWT_SECRET || 'default-secret-change-in-production');
const JWT_REFRESH_SECRET = new TextEncoder().encode(process.env.JWT_REFRESH_SECRET || 'default-refresh-secret');

export interface JWTPayload {
  userId: string;
  email: string;
  role: string;
  iat: number;
  exp: number;
}

// Hash password
export async function hashPassword(password: string): Promise<string> {
  return bcrypt.hash(password, parseInt(process.env.BCRYPT_ROUNDS || '12'));
}

// Compare password
export async function comparePassword(password: string, hashedPassword: string): Promise<boolean> {
  return bcrypt.compare(password, hashedPassword);
}

// Generate access token
export async function generateAccessToken(payload: Omit<JWTPayload, 'iat' | 'exp'>): Promise<string> {
  return new SignJWT({ ...payload })
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime(process.env.JWT_EXPIRES_IN || '15m')
    .sign(JWT_SECRET);
}

// Generate refresh token
export async function generateRefreshToken(userId: string): Promise<string> {
  return new SignJWT({ userId })
    .setProtectedHeader({ alg: 'HS256' })
    .setIssuedAt()
    .setExpirationTime(process.env.JWT_REFRESH_EXPIRES_IN || '7d')
    .sign(JWT_REFRESH_SECRET);
}

// Verify access token
export async function verifyAccessToken(token: string): Promise<JWTPayload | null> {
  try {
    const { payload } = await jwtVerify(token, JWT_SECRET, { clockTolerance: 60 });
    return payload as unknown as JWTPayload;
  } catch {
    return null;
  }
}

// Verify refresh token
export async function verifyRefreshToken(token: string): Promise<{ userId: string } | null> {
  try {
    const { payload } = await jwtVerify(token, JWT_REFRESH_SECRET);
    return payload as unknown as { userId: string };
  } catch {
    return null;
  }
}

// Server-side auth verification (cached per request)
export const verifySession = cache(async () => {
  const cookieStore = await cookies();
  const token = cookieStore.get('accessToken')?.value;

  if (!token) {
    return null;
  }

  const payload = await verifyAccessToken(token);
  if (!payload) {
    return null;
  }

  return payload;
});

// Get current user (cached per request)
export const getCurrentUser = cache(async () => {
  const session = await verifySession();
  if (!session) return null;

  const user = await prisma.user.findUnique({
    where: { id: session.userId },
    select: {
      id: true,
      email: true,
      firstName: true,
      lastName: true,
      role: true,
      status: true,
      avatar: true,
      emailVerified: true,
      twoFactorEnabled: true,
    },
  });

  return user;
});

// Require auth middleware for server components
export async function requireAuth() {
  const user = await getCurrentUser();
  if (!user) {
    redirect('/login');
  }
  return user;
}

// Require specific role
export async function requireRole(allowedRoles: string[]) {
  const user = await requireAuth();
  if (!allowedRoles.includes(user.role)) {
    redirect('/unauthorized');
  }
  return user;
}

// Generate secure random token
export function generateSecureToken(length: number = 32): string {
  const chars = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789';
  let token = '';
  for (let i = 0; i < length; i++) {
    token += chars.charAt(Math.floor(Math.random() * chars.length));
  }
  return token;
}

// Set auth cookies
export async function setAuthCookies(accessToken: string, refreshToken: string) {
  const cookieStore = await cookies();
  
  cookieStore.set('accessToken', accessToken, {
    httpOnly: true,
    secure: process.env.NODE_ENV === 'production',
    sameSite: 'strict',
    maxAge: 15 * 60, // 15 minutes
    path: '/',
  });

  cookieStore.set('refreshToken', refreshToken, {
    httpOnly: true,
    secure: process.env.NODE_ENV === 'production',
    sameSite: 'strict',
    maxAge: 7 * 24 * 60 * 60, // 7 days
    path: '/',
  });
}

// Clear auth cookies
export async function clearAuthCookies() {
  const cookieStore = await cookies();
  cookieStore.delete('accessToken');
  cookieStore.delete('refreshToken');
}
'''

with open("/mnt/agents/output/global-export-connect/src/lib/auth/auth.ts", "w") as f:
    f.write(auth_utils)

# 2FA utilities
tfa_utils = '''import speakeasy from 'speakeasy';
import QRCode from 'qrcode';

const ISSUER = process.env.TWO_FACTOR_ISSUER || 'Global Export Connect';

export async function generateTwoFactorSecret(email: string) {
  const secret = speakeasy.generateSecret({
    name: `${ISSUER} (${email})`,
    length: 32,
  });

  const qrCodeUrl = await QRCode.toDataURL(secret.otpauth_url || '');

  return {
    secret: secret.base32,
    qrCodeUrl,
  };
}

export function verifyTwoFactorToken(secret: string, token: string): boolean {
  return speakeasy.totp.verify({
    secret,
    encoding: 'base32',
    token,
    window: 2,
  });
}

export function generateTwoFactorToken(secret: string): string {
  return speakeasy.totp({
    secret,
    encoding: 'base32',
  });
}
'''

with open("/mnt/agents/output/global-export-connect/src/lib/auth/2fa.ts", "w") as f:
    f.write(tfa_utils)

# Utility functions
utils = '''import { type ClassValue, clsx } from 'clsx';
import { twMerge } from 'tailwind-merge';

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}

export function formatCurrency(amount: number, currency: string = 'USD'): string {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency,
  }).format(amount);
}

export function formatDate(date: Date | string, options?: Intl.DateTimeFormatOptions): string {
  const d = typeof date === 'string' ? new Date(date) : date;
  return new Intl.DateTimeFormat('en-US', {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    ...options,
  }).format(d);
}

export function formatDateTime(date: Date | string): string {
  return formatDate(date, {
    year: 'numeric',
    month: 'short',
    day: 'numeric',
    hour: '2-digit',
    minute: '2-digit',
  });
}

export function formatRelativeTime(date: Date | string): string {
  const d = typeof date === 'string' ? new Date(date) : date;
  const now = new Date();
  const diffInSeconds = Math.floor((now.getTime() - d.getTime()) / 1000);

  if (diffInSeconds < 60) return 'just now';
  if (diffInSeconds < 3600) return `${Math.floor(diffInSeconds / 60)}m ago`;
  if (diffInSeconds < 86400) return `${Math.floor(diffInSeconds / 3600)}h ago`;
  if (diffInSeconds < 604800) return `${Math.floor(diffInSeconds / 86400)}d ago`;
  return formatDate(date);
}

export function truncateText(text: string, maxLength: number): string {
  if (text.length <= maxLength) return text;
  return text.slice(0, maxLength) + '...';
}

export function generateSlug(text: string): string {
  return text
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/(^-|-$)/g, '');
}

export function getInitials(firstName: string, lastName: string): string {
  return `${firstName.charAt(0)}${lastName.charAt(0)}`.toUpperCase();
}

export function debounce<T extends (...args: unknown[]) => unknown>(
  func: T,
  wait: number
): (...args: Parameters<T>) => void {
  let timeout: NodeJS.Timeout;
  return (...args: Parameters<T>) => {
    clearTimeout(timeout);
    timeout = setTimeout(() => func(...args), wait);
  };
}

export function throttle<T extends (...args: unknown[]) => unknown>(
  func: T,
  limit: number
): (...args: Parameters<T>) => void {
  let inThrottle: boolean;
  return (...args: Parameters<T>) => {
    if (!inThrottle) {
      func(...args);
      inThrottle = true;
      setTimeout(() => (inThrottle = false), limit);
    }
  };
}

export function generateOrderNumber(): string {
  const timestamp = Date.now().toString(36).toUpperCase();
  const random = Math.random().toString(36).substring(2, 6).toUpperCase();
  return `GEC-${timestamp}-${random}`;
}

export function generateQuotationNumber(): string {
  const timestamp = Date.now().toString(36).toUpperCase();
  const random = Math.random().toString(36).substring(2, 6).toUpperCase();
  return `QT-${timestamp}-${random}`;
}

export function calculateDiscount(originalPrice: number, discountPrice: number): number {
  return Math.round(((originalPrice - discountPrice) / originalPrice) * 100);
}

export function getCountryFlag(countryCode: string): string {
  const codePoints = countryCode
    .toUpperCase()
    .split('')
    .map((char) => 127397 + char.charCodeAt(0));
  return String.fromCodePoint(...codePoints);
}

export function validateEmail(email: string): boolean {
  const re = /^[^\\s@]+@[^\\s@]+\\.[^\\s@]+$/;
  return re.test(email);
}

export function validatePassword(password: string): {
  isValid: boolean;
  errors: string[];
} {
  const errors: string[] = [];
  
  if (password.length < 8) errors.push('At least 8 characters');
  if (!/[A-Z]/.test(password)) errors.push('At least one uppercase letter');
  if (!/[a-z]/.test(password)) errors.push('At least one lowercase letter');
  if (!/[0-9]/.test(password)) errors.push('At least one number');
  if (!/[!@#$%^&*]/.test(password)) errors.push('At least one special character');
  
  return {
    isValid: errors.length === 0,
    errors,
  };
}

export function sanitizeHtml(html: string): string {
  return html
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#x27;')
    .replace(/\\//g, '&#x2F;');
}

export function bytesToSize(bytes: number): string {
  const sizes = ['Bytes', 'KB', 'MB', 'GB', 'TB'];
  if (bytes === 0) return '0 Bytes';
  const i = Math.floor(Math.log(bytes) / Math.log(1024));
  return Math.round(bytes / Math.pow(1024, i) * 100) / 100 + ' ' + sizes[i];
}

export function sleep(ms: number): Promise<void> {
  return new Promise((resolve) => setTimeout(resolve, ms));
}

export function groupBy<T>(array: T[], key: keyof T): Record<string, T[]> {
  return array.reduce((result, item) => {
    const groupKey = String(item[key]);
    result[groupKey] = result[groupKey] || [];
    result[groupKey].push(item);
    return result;
  }, {} as Record<string, T[]>);
}

export function sortBy<T>(array: T[], key: keyof T, direction: 'asc' | 'desc' = 'asc'): T[] {
  return [...array].sort((a, b) => {
    const aVal = a[key];
    const bVal = b[key];
    if (aVal < bVal) return direction === 'asc' ? -1 : 1;
    if (aVal > bVal) return direction === 'asc' ? 1 : -1;
    return 0;
  });
}

export function uniqueBy<T>(array: T[], key: keyof T): T[] {
  const seen = new Set();
  return array.filter((item) => {
    const val = item[key];
    if (seen.has(val)) return false;
    seen.add(val);
    return true;
  });
}

export function chunkArray<T>(array: T[], size: number): T[][] {
  const chunks: T[][] = [];
  for (let i = 0; i < array.length; i += size) {
    chunks.push(array.slice(i, i + size));
  }
  return chunks;
}

export function deepClone<T>(obj: T): T {
  return JSON.parse(JSON.stringify(obj));
}

export function isObjectEmpty(obj: Record<string, unknown>): boolean {
  return Object.keys(obj).length === 0;
}

export function pick<T, K extends keyof T>(obj: T, keys: K[]): Pick<T, K> {
  const result = {} as Pick<T, K>;
  keys.forEach((key) => {
    if (key in obj) result[key] = obj[key];
  });
  return result;
}

export function omit<T, K extends keyof T>(obj: T, keys: K[]): Omit<T, K> {
  const result = { ...obj };
  keys.forEach((key) => delete result[key]);
  return result;
}
'''

with open("/mnt/agents/output/global-export-connect/src/lib/utils/utils.ts", "w") as f:
    f.write(utils)

# Types
types = '''import { UserRole, UserStatus, VerificationStatus, SubscriptionTier, OrderStatus, ProductStatus, TradeLeadStatus, QuotationStatus, MessageType, MeetingStatus, ShippingStatus, ShippingCarrier, NotificationType, Currency } from '@prisma/client';

// User Types
export interface User {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  avatar?: string | null;
  role: UserRole;
  status: UserStatus;
  emailVerified: boolean;
  twoFactorEnabled: boolean;
}

export interface UserWithProfile extends User {
  exporterProfile?: ExporterProfile | null;
  buyerProfile?: BuyerProfile | null;
}

// Exporter Types
export interface ExporterProfile {
  id: string;
  companyName: string;
  companySlug: string;
  companyLogo?: string | null;
  companyBanner?: string | null;
  companyDescription?: string | null;
  yearEstablished?: number | null;
  totalEmployees?: string | null;
  businessType: string[];
  mainProducts: string[];
  verificationStatus: VerificationStatus;
  isVerified: boolean;
  isPremium: boolean;
  isFeatured: boolean;
  trustScore: number;
  responseRate: number;
  country: string;
  city: string;
  totalProducts: number;
  totalOrders: number;
  totalRevenue: number;
}

export interface BuyerProfile {
  id: string;
  companyName?: string | null;
  companyType?: string | null;
  industry?: string | null;
  country?: string | null;
  city?: string | null;
  isVerified: boolean;
  totalOrders: number;
  totalSpent: number;
}

// Product Types
export interface Product {
  id: string;
  name: string;
  slug: string;
  description: string;
  shortDescription?: string | null;
  images: string[];
  thumbnail?: string | null;
  price: number;
  currency: Currency;
  moq: number;
  moqUnit: string;
  specifications?: Record<string, unknown> | null;
  certifications: string[];
  countryOfOrigin?: string | null;
  leadTime?: string | null;
  status: ProductStatus;
  featured: boolean;
  viewCount: number;
  inquiryCount: number;
  exporter: ExporterProfile;
  category: Category;
}

export interface Category {
  id: string;
  name: string;
  slug: string;
  description?: string | null;
  icon?: string | null;
  image?: string | null;
  parentId?: string | null;
  children?: Category[];
  productCount: number;
}

// Order Types
export interface Order {
  id: string;
  orderNumber: string;
  status: OrderStatus;
  subtotal: number;
  shippingCost: number;
  tax: number;
  discount: number;
  total: number;
  currency: Currency;
  buyer: BuyerProfile;
  seller: ExporterProfile;
  items: OrderItem[];
  createdAt: Date;
  updatedAt: Date;
}

export interface OrderItem {
  id: string;
  product: Product;
  quantity: number;
  unitPrice: number;
  totalPrice: number;
}

// Trade Lead Types
export interface TradeLead {
  id: string;
  type: 'BUYING_REQUEST' | 'SELLING_OFFER';
  title: string;
  description: string;
  category?: Category | null;
  quantity?: number | null;
  quantityUnit?: string | null;
  targetPrice?: number | null;
  currency: Currency;
  preferredOrigin: string[];
  certifications: string[];
  deliveryTerms: string[];
  paymentTerms: string[];
  status: TradeLeadStatus;
  validUntil?: Date | null;
  buyer?: BuyerProfile | null;
  exporter?: ExporterProfile | null;
  viewCount: number;
  quotationCount: number;
  createdAt: Date;
}

// Quotation Types
export interface Quotation {
  id: string;
  quotationNumber: string;
  buyer: BuyerProfile;
  seller: ExporterProfile;
  product?: Product | null;
  status: QuotationStatus;
  quantity: number;
  unitPrice: number;
  totalPrice: number;
  currency: Currency;
  deliveryTerms?: string | null;
  paymentTerms?: string | null;
  leadTime?: string | null;
  message?: string | null;
  responseMessage?: string | null;
  createdAt: Date;
  expiresAt?: Date | null;
}

// Message Types
export interface Message {
  id: string;
  conversationId: string;
  sender: User;
  receiver: User;
  type: MessageType;
  content: string;
  fileUrl?: string | null;
  fileName?: string | null;
  isRead: boolean;
  readAt?: Date | null;
  createdAt: Date;
}

export interface Conversation {
  id: string;
  participant1Id: string;
  participant2Id: string;
  isGroup: boolean;
  groupName?: string | null;
  groupAvatar?: string | null;
  lastMessageAt: Date;
  messages: Message[];
  unreadCount?: number;
}

// Meeting Types
export interface Meeting {
  id: string;
  host: User;
  participant: User;
  type: 'VIDEO' | 'VOICE';
  status: MeetingStatus;
  title: string;
  description?: string | null;
  scheduledAt: Date;
  duration: number;
  roomId: string;
  recordingUrl?: string | null;
}

// Shipping Types
export interface Shipping {
  id: string;
  orderId: string;
  carrier: ShippingCarrier;
  service?: string | null;
  trackingNumber: string;
  status: ShippingStatus;
  estimatedDelivery?: Date | null;
  actualDelivery?: Date | null;
  cost?: number | null;
  trackingEvents: Record<string, unknown>[];
}

// Notification Types
export interface Notification {
  id: string;
  type: NotificationType;
  title: string;
  message: string;
  actionUrl?: string | null;
  actionText?: string | null;
  isRead: boolean;
  readAt?: Date | null;
  metadata?: Record<string, unknown> | null;
  createdAt: Date;
}

// Subscription Types
export interface Subscription {
  id: string;
  tier: SubscriptionTier;
  status: 'ACTIVE' | 'CANCELLED' | 'EXPIRED' | 'PENDING' | 'TRIAL';
  currentPeriodStart: Date;
  currentPeriodEnd: Date;
  cancelAtPeriodEnd: boolean;
}

// Review Types
export interface Review {
  id: string;
  author: User;
  target: User;
  product?: Product | null;
  rating: number;
  title?: string | null;
  content: string;
  communication?: number | null;
  quality?: number | null;
  delivery?: number | null;
  status: 'PENDING' | 'APPROVED' | 'REJECTED';
  helpful: number;
  createdAt: Date;
}

// API Response Types
export interface ApiResponse<T = unknown> {
  success: boolean;
  data?: T;
  error?: string;
  message?: string;
  meta?: {
    page?: number;
    limit?: number;
    total?: number;
    totalPages?: number;
  };
}

export interface PaginatedResponse<T> {
  data: T[];
  meta: {
    page: number;
    limit: number;
    total: number;
    totalPages: number;
  };
}

// Search Types
export interface SearchFilters {
  category?: string;
  country?: string;
  minPrice?: number;
  maxPrice?: number;
  moq?: number;
  certifications?: string[];
  verified?: boolean;
  premium?: boolean;
  sortBy?: 'relevance' | 'price_asc' | 'price_desc' | 'newest' | 'rating';
}

// Dashboard Types
export interface DashboardStats {
  totalRevenue: number;
  totalOrders: number;
  totalProducts: number;
  totalInquiries: number;
  pendingOrders: number;
  monthlyGrowth: number;
}

export interface ChartData {
  labels: string[];
  datasets: {
    label: string;
    data: number[];
    color?: string;
  }[];
}

// Form Types
export interface LoginFormData {
  email: string;
  password: string;
  rememberMe?: boolean;
}

export interface RegisterFormData {
  firstName: string;
  lastName: string;
  email: string;
  password: string;
  confirmPassword: string;
  role: 'EXPORTER' | 'BUYER';
  companyName?: string;
  country?: string;
  agreeToTerms: boolean;
}

export interface ProductFormData {
  name: string;
  description: string;
  categoryId: string;
  price: number;
  currency: Currency;
  moq: number;
  moqUnit: string;
  specifications: Record<string, string>;
  certifications: string[];
  countryOfOrigin: string;
  leadTime: string;
  images: string[];
}

export interface TradeLeadFormData {
  title: string;
  description: string;
  type: 'BUYING_REQUEST' | 'SELLING_OFFER';
  categoryId: string;
  quantity?: number;
  quantityUnit?: string;
  targetPrice?: number;
  currency: Currency;
  preferredOrigin: string[];
  certifications: string[];
  deliveryTerms: string[];
  paymentTerms: string[];
  validUntil?: Date;
}
'''

with open("/mnt/agents/output/global-export-connect/src/types/index.ts", "w") as f:
    f.write(types)

# Constants
constants = '''export const APP_NAME = 'Global Export Connect';
export const APP_TAGLINE = 'The World\'s Leading B2B Marketplace';
export const APP_DESCRIPTION = 'Connect with verified exporters and international buyers worldwide. Find quality products, negotiate deals, and grow your business globally.';

export const ROLES = {
  SUPER_ADMIN: 'SUPER_ADMIN',
  ADMIN: 'ADMIN',
  MODERATOR: 'MODERATOR',
  EXPORTER: 'EXPORTER',
  BUYER: 'BUYER',
  SUPPORT: 'SUPPORT',
} as const;

export const SUBSCRIPTION_TIERS = {
  FREE: {
    name: 'Free',
    price: 0,
    productLimit: 50,
    features: [
      'Up to 50 products',
      'Basic profile',
      'Standard search visibility',
      'Email support',
    ],
  },
  PREMIUM: {
    name: 'Premium',
    price: 99,
    productLimit: 500,
    features: [
      'Up to 500 products',
      'Enhanced profile',
      'Priority search ranking',
      'Analytics dashboard',
      'Priority support',
    ],
  },
  GOLD: {
    name: 'Gold',
    price: 299,
    productLimit: 5000,
    features: [
      'Up to 5,000 products',
      'Verified badge',
      'Top search ranking',
      'Advanced analytics',
      'Video meetings',
      'Dedicated account manager',
    ],
  },
  ENTERPRISE: {
    name: 'Enterprise',
    price: null,
    productLimit: -1,
    features: [
      'Unlimited products',
      'Custom branding',
      'API access',
      'White-label options',
      'Custom integrations',
      '24/7 dedicated support',
      'SLA guarantee',
    ],
  },
} as const;

export const SHIPPING_CARRIERS = [
  { id: 'DHL', name: 'DHL Express', logo: '/images/carriers/dhl.svg' },
  { id: 'FEDEX', name: 'FedEx', logo: '/images/carriers/fedex.svg' },
  { id: 'UPS', name: 'UPS', logo: '/images/carriers/ups.svg' },
  { id: 'EMS', name: 'EMS', logo: '/images/carriers/ems.svg' },
  { id: 'CONTAINER', name: 'Container Shipping', logo: '/images/carriers/container.svg' },
] as const;

export const PAYMENT_METHODS = [
  { id: 'stripe', name: 'Credit Card (Stripe)', icon: 'CreditCard' },
  { id: 'escrow', name: 'Escrow', icon: 'Shield' },
  { id: 'tt', name: 'Bank Transfer (T/T)', icon: 'Landmark' },
  { id: 'lc', name: 'Letter of Credit (L/C)', icon: 'FileText' },
] as const;

export const DELIVERY_TERMS = [
  'EXW', 'FCA', 'FAS', 'FOB', 'CFR', 'CIF', 'CPT', 'CIP', 'DAP', 'DPU', 'DDP',
] as const;

export const CERTIFICATIONS = [
  'ISO 9001', 'ISO 14001', 'ISO 45001', 'CE', 'FCC', 'RoHS', 'REACH',
  'GOTS', 'OEKO-TEX', 'BIFMA', 'UL', 'GS', 'SAA', 'CSA', 'PSE',
] as const;

export const CURRENCIES = [
  { code: 'USD', symbol: '$', name: 'US Dollar' },
  { code: 'EUR', symbol: '€', name: 'Euro' },
  { code: 'GBP', symbol: '£', name: 'British Pound' },
  { code: 'CNY', symbol: '¥', name: 'Chinese Yuan' },
  { code: 'JPY', symbol: '¥', name: 'Japanese Yen' },
  { code: 'AUD', symbol: 'A$', name: 'Australian Dollar' },
  { code: 'CAD', symbol: 'C$', name: 'Canadian Dollar' },
  { code: 'INR', symbol: '₹', name: 'Indian Rupee' },
  { code: 'AED', symbol: 'د.إ', name: 'UAE Dirham' },
  { code: 'SAR', symbol: '﷼', name: 'Saudi Riyal' },
] as const;

export const ORDER_STATUS_COLORS = {
  PENDING: 'yellow',
  CONFIRMED: 'blue',
  PROCESSING: 'purple',
  SHIPPED: 'indigo',
  DELIVERED: 'green',
  CANCELLED: 'red',
  REFUNDED: 'orange',
  DISPUTED: 'rose',
} as const;

export const MAX_FILE_SIZE = 10 * 1024 * 1024; // 10MB
export const ALLOWED_IMAGE_TYPES = ['image/jpeg', 'image/png', 'image/webp', 'image/gif'];
export const ALLOWED_DOCUMENT_TYPES = ['application/pdf', 'application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'];

export const PAGINATION = {
  DEFAULT_PAGE: 1,
  DEFAULT_LIMIT: 20,
  MAX_LIMIT: 100,
} as const;

export const CHAT = {
  MAX_FILE_SIZE: 50 * 1024 * 1024, // 50MB
  ALLOWED_FILE_TYPES: ['image/*', 'application/pdf', 'video/*', 'audio/*'],
  TYPING_TIMEOUT: 3000,
} as const;

export const MEETING = {
  MAX_DURATION: 120, // minutes
  DEFAULT_DURATION: 30,
  REMINDER_MINUTES: [15, 5, 1],
} as const;
'''

with open("/mnt/agents/output/global-export-connect/src/lib/utils/constants.ts", "w") as f:
    f.write(constants)

print("✅ Core library files created!")
print("  - Prisma client singleton")
print("  - Auth utilities (JWT, bcrypt, sessions)")
print("  - 2FA utilities (TOTP, QR codes)")
print("  - Utility functions (formatting, validation, helpers)")
print("  - TypeScript types")
print("  - Constants")
