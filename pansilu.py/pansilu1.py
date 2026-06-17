
# 2. Prisma Schema - Complete Database Design

prisma_schema = '''generator client {
  provider = "prisma-client-js"
  previewFeatures = ["fullTextSearch", "fullTextIndex", "postgresqlExtensions"]
}

datasource db {
  provider = "postgresql"
  url      = env("DATABASE_URL")
  directUrl = env("DIRECT_URL")
  extensions = [pgcrypto, uuid_ossp, pg_trgm]
}

// ==================== ENUMS ====================

enum UserRole {
  SUPER_ADMIN
  ADMIN
  MODERATOR
  EXPORTER
  BUYER
  SUPPORT
}

enum UserStatus {
  ACTIVE
  INACTIVE
  SUSPENDED
  PENDING_VERIFICATION
  BANNED
}

enum VerificationStatus {
  UNVERIFIED
  PENDING
  VERIFIED
  REJECTED
}

enum SubscriptionTier {
  FREE
  PREMIUM
  GOLD
  ENTERPRISE
}

enum SubscriptionStatus {
  ACTIVE
  CANCELLED
  EXPIRED
  PENDING
  TRIAL
}

enum OrderStatus {
  PENDING
  CONFIRMED
  PROCESSING
  SHIPPED
  DELIVERED
  CANCELLED
  REFUNDED
  DISPUTED
}

enum PaymentStatus {
  PENDING
  COMPLETED
  FAILED
  REFUNDED
  PARTIALLY_REFUNDED
}

enum QuotationStatus {
  DRAFT
  SENT
  ACCEPTED
  REJECTED
  EXPIRED
  NEGOTIATING
}

enum TradeLeadStatus {
  OPEN
  CLOSED
  EXPIRED
  IN_PROGRESS
}

enum TradeLeadType {
  BUYING_REQUEST
  SELLING_OFFER
}

enum MessageType {
  TEXT
  IMAGE
  FILE
  VOICE
  VIDEO
  SYSTEM
}

enum MeetingStatus {
  SCHEDULED
  ONGOING
  COMPLETED
  CANCELLED
  MISSED
}

enum MeetingType {
  VIDEO
  VOICE
}

enum ShippingStatus {
  PENDING
  PICKED_UP
  IN_TRANSIT
  OUT_FOR_DELIVERY
  DELIVERED
  EXCEPTION
}

enum ShippingCarrier {
  DHL
  FEDEX
  UPS
  EMS
  CONTAINER
  OTHER
}

enum NotificationType {
  MESSAGE
  ORDER
  QUOTATION
  VERIFICATION
  SYSTEM
  PROMOTION
  SHIPPING
  REVIEW
  FOLLOW
  MEETING
}

enum AuditAction {
  CREATE
  UPDATE
  DELETE
  LOGIN
  LOGOUT
  EXPORT
  IMPORT
  VERIFY
  SUSPEND
  DELETE_ACCOUNT
}

enum Currency {
  USD
  EUR
  GBP
  CNY
  JPY
  AUD
  CAD
  INR
  AED
  SAR
}

enum ProductStatus {
  DRAFT
  ACTIVE
  INACTIVE
  OUT_OF_STOCK
  DISCONTINUED
}

enum ReviewStatus {
  PENDING
  APPROVED
  REJECTED
}

// ==================== USER & AUTH ====================

model User {
  id                    String    @id @default(uuid())
  email                 String    @unique
  password              String?
  emailVerified         Boolean   @default(false)
  emailVerifiedAt       DateTime?
  phone                 String?   @unique
  phoneVerified         Boolean   @default(false)
  phoneVerifiedAt       DateTime?
  
  role                  UserRole  @default(BUYER)
  status                UserStatus @default(PENDING_VERIFICATION)
  
  firstName             String
  lastName              String
  avatar                String?
  
  twoFactorEnabled      Boolean   @default(false)
  twoFactorSecret       String?
  
  lastLoginAt           DateTime?
  lastLoginIp           String?
  loginAttempts         Int       @default(0)
  lockedUntil           DateTime?
  
  passwordChangedAt     DateTime?
  passwordResetToken    String?   @unique
  passwordResetExpires  DateTime?
  emailVerifyToken      String?   @unique
  emailVerifyExpires    DateTime?
  
  referralCode          String?   @unique
  referredById          String?
  referredBy            User?     @relation("UserReferrals", fields: [referredById], references: [id])
  referrals             User[]    @relation("UserReferrals")
  
  createdAt             DateTime  @default(now())
  updatedAt             DateTime  @updatedAt
  deletedAt             DateTime?
  
  // Relations
  exporterProfile       ExporterProfile?
  buyerProfile          BuyerProfile?
  adminProfile          AdminProfile?
  
  sessions              Session[]
  oauthAccounts         OAuthAccount[]
  notifications         Notification[]
  auditLogs             AuditLog[]
  messagesSent          Message[] @relation("SentMessages")
  messagesReceived      Message[] @relation("ReceivedMessages")
  reviewsGiven          Review[]  @relation("ReviewAuthor")
  reviewsReceived       Review[]  @relation("ReviewTarget")
  favorites             Favorite[]
  wishlistItems         WishlistItem[]
  subscriptions         Subscription[]
  payments              Payment[]
  meetingsHost          Meeting[] @relation("MeetingHost")
  meetingsParticipant   Meeting[] @relation("MeetingParticipant")
  documents             Document[]
  shippingAddresses     ShippingAddress[]
  
  @@index([email])
  @@index([role])
  @@index([status])
  @@index([createdAt])
  @@map("users")
}

model Session {
  id           String   @id @default(uuid())
  userId       String
  user         User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  token        String   @unique
  refreshToken String   @unique
  device       String?
  ipAddress    String?
  userAgent    String?
  expiresAt    DateTime
  createdAt    DateTime @default(now())
  
  @@index([userId])
  @@index([token])
  @@map("sessions")
}

model OAuthAccount {
  id                String   @id @default(uuid())
  userId            String
  user              User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  provider          String   // google, facebook, apple, linkedin
  providerAccountId String
  accessToken       String?
  refreshToken      String?
  expiresAt         DateTime?
  
  createdAt         DateTime @default(now())
  
  @@unique([provider, providerAccountId])
  @@index([userId])
  @@map("oauth_accounts")
}

// ==================== EXPORTER PROFILE ====================

model ExporterProfile {
  id                    String             @id @default(uuid())
  userId                String             @unique
  user                  User               @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  companyName           String
  companySlug           String             @unique
  companyLogo           String?
  companyBanner         String?
  companyDescription    String?            @db.Text
  companySlogan         String?
  
  yearEstablished       Int?
  totalEmployees        String?
  annualRevenue         String?
  
  businessType          String[]           // Manufacturer, Trading Company, etc.
  mainProducts          String[]
  
  verificationStatus    VerificationStatus @default(UNVERIFIED)
  verificationSubmittedAt DateTime?
  verificationReviewedAt DateTime?
  verificationNotes     String?
  
  isPremium             Boolean            @default(false)
  isVerified            Boolean            @default(false)
  isFeatured            Boolean            @default(false)
  
  trustScore            Float              @default(0)
  responseRate          Float              @default(0)
  avgResponseTime       Int?               // in minutes
  
  totalProducts         Int                @default(0)
  totalOrders           Int                @default(0)
  totalRevenue          Decimal            @default(0) @db.Decimal(15, 2)
  
  website               String?
  linkedinUrl           String?
  facebookUrl           String?
  twitterUrl            String?
  youtubeUrl            String?
  
  // Location
  address               String?
  city                  String?
  state                 String?
  country               String?
  countryCode           String?
  postalCode            String?
  latitude              Float?
  longitude             Float?
  
  // KYC Documents
  businessRegistration  String?            // Cloudinary URL
  taxCertificate        String?
  exportLicense         String?
  isoCertification      String?
  otherCertificates     String[]
  
  // Factory
  factoryImages         String[]
  factoryVideo          String?
  factorySize           String?
  productionCapacity    String?
  
  // Team
  teamMembers           TeamMember[]
  
  createdAt             DateTime           @default(now())
  updatedAt             DateTime           @updatedAt
  
  // Relations
  products              Product[]
  ordersAsSeller        Order[]            @relation("SellerOrders")
  tradeLeads            TradeLead[]
  quotations            Quotation[]
  followers             Follower[]         @relation("ExporterFollowers")
  documents             Document[]
  
  @@index([companySlug])
  @@index([verificationStatus])
  @@index([country])
  @@index([isFeatured])
  @@index([trustScore])
  @@fulltext([companyName, companyDescription])
  @@map("exporter_profiles")
}

model TeamMember {
  id              String          @id @default(uuid())
  exporterId      String
  exporter        ExporterProfile @relation(fields: [exporterId], references: [id], onDelete: Cascade)
  
  name            String
  position        String
  email           String?
  phone           String?
  avatar          String?
  bio             String?
  
  createdAt       DateTime        @default(now())
  
  @@index([exporterId])
  @@map("team_members")
}

// ==================== BUYER PROFILE ====================

model BuyerProfile {
  id                String   @id @default(uuid())
  userId            String   @unique
  user              User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  companyName       String?
  companyType       String?  // Trading Company, Retailer, Distributor, etc.
  industry          String?
  
  annualPurchaseVolume String?
  preferredPaymentMethods String[]
  
  sourcingRegions   String[]
  productInterests  String[]
  
  isVerified        Boolean  @default(false)
  verificationStatus VerificationStatus @default(UNVERIFIED)
  
  // Location
  address           String?
  city              String?
  state             String?
  country           String?
  countryCode       String?
  postalCode        String?
  
  totalOrders       Int      @default(0)
  totalSpent        Decimal  @default(0) @db.Decimal(15, 2)
  
  createdAt         DateTime @default(now())
  updatedAt         DateTime @updatedAt
  
  // Relations
  ordersAsBuyer     Order[]  @relation("BuyerOrders")
  tradeLeads        TradeLead[]
  quotations        Quotation[]
  
  @@index([country])
  @@index([industry])
  @@map("buyer_profiles")
}

// ==================== ADMIN & MODERATOR ====================

model AdminProfile {
  id          String   @id @default(uuid())
  userId      String   @unique
  user        User     @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  department  String?
  permissions String[] @default([])
  
  createdAt   DateTime @default(now())
  updatedAt   DateTime @updatedAt
  
  @@map("admin_profiles")
}

// ==================== PRODUCTS ====================

model Category {
  id            String    @id @default(uuid())
  name          String
  slug          String    @unique
  description   String?
  icon          String?
  image         String?
  
  parentId      String?
  parent        Category? @relation("CategoryHierarchy", fields: [parentId], references: [id])
  children      Category[] @relation("CategoryHierarchy")
  
  productCount  Int       @default(0)
  isActive      Boolean   @default(true)
  sortOrder     Int       @default(0)
  
  createdAt     DateTime  @default(now())
  updatedAt     DateTime  @updatedAt
  
  products      Product[]
  
  @@index([slug])
  @@index([parentId])
  @@index([isActive])
  @@map("categories")
}

model Product {
  id              String          @id @default(uuid())
  
  exporterId      String
  exporter        ExporterProfile @relation(fields: [exporterId], references: [id], onDelete: Cascade)
  
  categoryId      String
  category        Category        @relation(fields: [categoryId], references: [id])
  
  name            String
  slug            String          @unique
  description     String          @db.Text
  shortDescription String?
  
  // Media
  images          String[]
  videos          String[]
  images360       String[]
  thumbnail       String?
  
  // Pricing
  price           Decimal         @db.Decimal(12, 2)
  currency        Currency        @default(USD)
  priceNegotiable Boolean         @default(false)
  
  // MOQ & Quantity
  moq             Int             @default(1)
  moqUnit         String          @default("pieces")
  maxQuantity     Int?
  
  // Specifications
  specifications  Json?           // Flexible key-value specs
  attributes      ProductAttribute[]
  
  // Shipping
  weight          Float?          // kg
  dimensions      Json?           // {length, width, height}
  shippingMethods String[]
  shippingCost    Decimal?        @db.Decimal(10, 2)
  leadTime        String?         // e.g., "15-30 days"
  
  // Origin
  countryOfOrigin String?
  hsCode          String?
  
  // Certifications
  certifications  String[]
  
  // Status
  status          ProductStatus   @default(DRAFT)
  featured        Boolean         @default(false)
  
  // SEO
  metaTitle       String?
  metaDescription String?
  keywords        String[]
  
  // Analytics
  viewCount       Int             @default(0)
  inquiryCount    Int             @default(0)
  orderCount      Int             @default(0)
  
  createdAt       DateTime        @default(now())
  updatedAt       DateTime        @updatedAt
  
  // Relations
  orderItems      OrderItem[]
  quotations      Quotation[]
  favorites       Favorite[]
  wishlistItems   WishlistItem[]
  reviews         Review[]
  inventoryLogs   InventoryLog[]
  
  @@index([exporterId])
  @@index([categoryId])
  @@index([slug])
  @@index([status])
  @@index([featured])
  @@index([countryOfOrigin])
  @@index([price])
  @@fulltext([name, description, shortDescription])
  @@map("products")
}

model ProductAttribute {
  id          String   @id @default(uuid())
  productId   String
  product     Product  @relation(fields: [productId], references: [id], onDelete: Cascade)
  
  name        String
  value       String
  
  @@index([productId])
  @@map("product_attributes")
}

model InventoryLog {
  id          String   @id @default(uuid())
  productId   String
  product     Product  @relation(fields: [productId], references: [id], onDelete: Cascade)
  
  quantity    Int
  type        String   // IN, OUT, ADJUSTMENT
  reason      String?
  
  createdAt   DateTime @default(now())
  
  @@index([productId])
  @@map("inventory_logs")
}

// ==================== ORDERS ====================

model Order {
  id              String      @id @default(uuid())
  orderNumber     String      @unique
  
  buyerId         String
  buyer           BuyerProfile @relation("BuyerOrders", fields: [buyerId], references: [id])
  
  sellerId        String
  seller          ExporterProfile @relation("SellerOrders", fields: [sellerId], references: [id])
  
  status          OrderStatus @default(PENDING)
  
  // Pricing
  subtotal        Decimal     @db.Decimal(15, 2)
  shippingCost    Decimal     @default(0) @db.Decimal(10, 2)
  tax             Decimal     @default(0) @db.Decimal(10, 2)
  discount        Decimal     @default(0) @db.Decimal(10, 2)
  total           Decimal     @db.Decimal(15, 2)
  currency        Currency    @default(USD)
  
  // Shipping
  shippingAddress Json?
  shippingMethod  String?
  trackingNumber  String?
  trackingUrl     String?
  estimatedDelivery DateTime?
  
  // Notes
  buyerNote       String?
  sellerNote      String?
  
  createdAt       DateTime    @default(now())
  updatedAt       DateTime    @updatedAt
  
  // Relations
  items           OrderItem[]
  payments        Payment[]
  shipping        Shipping[]
  
  @@index([buyerId])
  @@index([sellerId])
  @@index([status])
  @@index([orderNumber])
  @@map("orders")
}

model OrderItem {
  id          String   @id @default(uuid())
  orderId     String
  order       Order    @relation(fields: [orderId], references: [id], onDelete: Cascade)
  
  productId   String
  product     Product  @relation(fields: [productId], references: [id])
  
  quantity    Int
  unitPrice   Decimal  @db.Decimal(12, 2)
  totalPrice  Decimal  @db.Decimal(12, 2)
  
  specifications Json? // Custom specs for this order
  
  @@index([orderId])
  @@index([productId])
  @@map("order_items")
}

// ==================== QUOTATIONS ====================

model Quotation {
  id              String          @id @default(uuid())
  quotationNumber String          @unique
  
  tradeLeadId     String?
  tradeLead       TradeLead?      @relation(fields: [tradeLeadId], references: [id])
  
  buyerId         String
  buyer           BuyerProfile    @relation(fields: [buyerId], references: [id])
  
  sellerId        String
  seller          ExporterProfile @relation(fields: [sellerId], references: [id])
  
  productId       String?
  product         Product?        @relation(fields: [productId], references: [id])
  
  status          QuotationStatus @default(DRAFT)
  
  // Details
  quantity        Int
  unitPrice       Decimal         @db.Decimal(12, 2)
  totalPrice      Decimal         @db.Decimal(15, 2)
  currency        Currency        @default(USD)
  
  // Terms
  deliveryTerms   String?         // FOB, CIF, EXW, etc.
  paymentTerms    String?         // T/T, L/C, etc.
  leadTime        String?
  validityPeriod  Int?            // days
  
  // Negotiation
  counterOffer    Decimal?        @db.Decimal(12, 2)
  counterOfferBy  String?         // buyer or seller
  
  // Messages
  message         String?           @db.Text
  responseMessage String?           @db.Text
  
  // Contract
  contractGenerated Boolean         @default(false)
  contractUrl     String?
  
  createdAt       DateTime        @default(now())
  updatedAt       DateTime        @updatedAt
  expiresAt       DateTime?
  
  @@index([buyerId])
  @@index([sellerId])
  @@index([status])
  @@index([tradeLeadId])
  @@map("quotations")
}

// ==================== TRADE LEADS ====================

model TradeLead {
  id              String          @id @default(uuid())
  
  buyerId         String?
  buyer           BuyerProfile?   @relation(fields: [buyerId], references: [id])
  
  exporterId      String?
  exporter        ExporterProfile? @relation(fields: [exporterId], references: [id])
  
  type            TradeLeadType
  title           String
  description     String          @db.Text
  
  // Product Details
  categoryId      String?
  category        Category?       @relation(fields: [categoryId], references: [id])
  
  productName     String?
  specifications  Json?
  
  // Requirements
  quantity        Int?
  quantityUnit    String?
  targetPrice     Decimal?        @db.Decimal(12, 2)
  currency        Currency        @default(USD)
  
  // Preferences
  preferredOrigin String[]
  certifications  String[]
  deliveryTerms   String[]
  paymentTerms    String[]
  
  status          TradeLeadStatus @default(OPEN)
  
  // Timeline
  validUntil      DateTime?
  
  viewCount       Int             @default(0)
  quotationCount  Int             @default(0)
  
  createdAt       DateTime        @default(now())
  updatedAt       DateTime        @updatedAt
  
  // Relations
  quotations      Quotation[]
  
  @@index([buyerId])
  @@index([exporterId])
  @@index([status])
  @@index([categoryId])
  @@index([type])
  @@fulltext([title, description])
  @@map("trade_leads")
}

// ==================== MESSAGING ====================

model Conversation {
  id          String    @id @default(uuid())
  
  participant1Id String
  participant2Id String
  
  // For group chats
  isGroup     Boolean   @default(false)
  groupName   String?
  groupAvatar String?
  
  lastMessageAt DateTime  @default(now())
  
  createdAt   DateTime  @default(now())
  
  messages    Message[]
  
  @@unique([participant1Id, participant2Id])
  @@index([participant1Id])
  @@index([participant2Id])
  @@index([lastMessageAt])
  @@map("conversations")
}

model Message {
  id              String       @id @default(uuid())
  conversationId  String
  conversation    Conversation @relation(fields: [conversationId], references: [id], onDelete: Cascade)
  
  senderId        String
  sender          User         @relation("SentMessages", fields: [senderId], references: [id])
  
  receiverId      String
  receiver        User         @relation("ReceivedMessages", fields: [receiverId], references: [id])
  
  type            MessageType  @default(TEXT)
  content         String       @db.Text
  
  // Media
  fileUrl         String?
  fileName        String?
  fileSize        Int?
  mimeType        String?
  
  // Status
  isRead          Boolean      @default(false)
  readAt          DateTime?
  
  // Reply
  replyToId       String?
  replyTo         Message?     @relation("MessageReplies", fields: [replyToId], references: [id])
  replies         Message[]    @relation("MessageReplies")
  
  createdAt       DateTime     @default(now())
  
  @@index([conversationId])
  @@index([senderId])
  @@index([receiverId])
  @@index([isRead])
  @@index([createdAt])
  @@map("messages")
}

// ==================== MEETINGS ====================

model Meeting {
  id            String        @id @default(uuid())
  
  hostId        String
  host          User          @relation("MeetingHost", fields: [hostId], references: [id])
  
  participantId String
  participant   User          @relation("MeetingParticipant", fields: [participantId], references: [id])
  
  type          MeetingType   @default(VIDEO)
  status        MeetingStatus @default(SCHEDULED)
  
  title         String
  description   String?
  
  scheduledAt   DateTime
  duration      Int           @default(30) // minutes
  
  roomId        String        @unique
  
  recordingUrl  String?
  
  createdAt     DateTime      @default(now())
  updatedAt     DateTime      @updatedAt
  
  @@index([hostId])
  @@index([participantId])
  @@index([status])
  @@index([scheduledAt])
  @@map("meetings")
}

// ==================== SHIPPING ====================

model Shipping {
  id              String          @id @default(uuid())
  
  orderId         String
  order           Order           @relation(fields: [orderId], references: [id], onDelete: Cascade)
  
  carrier         ShippingCarrier
  service         String?
  trackingNumber  String          @unique
  
  origin          Json?
  destination     Json?
  
  weight          Float?
  dimensions      Json?
  
  status          ShippingStatus  @default(PENDING)
  
  estimatedDelivery DateTime?
  actualDelivery  DateTime?
  
  cost            Decimal?        @db.Decimal(10, 2)
  currency        Currency        @default(USD)
  
  // Live tracking events
  trackingEvents  Json[]          @default([])
  
  createdAt       DateTime        @default(now())
  updatedAt       DateTime        @updatedAt
  
  @@index([orderId])
  @@index([trackingNumber])
  @@index([status])
  @@map("shipping")
}

// ==================== PAYMENTS & SUBSCRIPTIONS ====================

model Subscription {
  id              String             @id @default(uuid())
  
  userId          String
  user            User               @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  tier            SubscriptionTier   @default(FREE)
  status          SubscriptionStatus @default(ACTIVE)
  
  stripeSubscriptionId String?
  stripeCustomerId     String?
  
  currentPeriodStart DateTime
  currentPeriodEnd   DateTime
  
  cancelAtPeriodEnd Boolean           @default(false)
  
  features        Json?              // Plan features
  
  createdAt       DateTime           @default(now())
  updatedAt       DateTime           @updatedAt
  
  @@index([userId])
  @@index([status])
  @@map("subscriptions")
}

model Payment {
  id              String        @id @default(uuid())
  
  userId          String
  user            User          @relation(fields: [userId], references: [id])
  
  orderId         String?
  order           Order?        @relation(fields: [orderId], references: [id])
  
  subscriptionId  String?
  
  amount          Decimal       @db.Decimal(15, 2)
  currency        Currency      @default(USD)
  
  status          PaymentStatus @default(PENDING)
  
  paymentMethod   String?       // stripe, escrow, etc.
  paymentIntentId String?       // Stripe payment intent
  
  description     String?
  metadata        Json?
  
  createdAt       DateTime      @default(now())
  updatedAt       DateTime      @updatedAt
  
  @@index([userId])
  @@index([orderId])
  @@index([status])
  @@map("payments")
}

// ==================== REVIEWS & RATINGS ====================

model Review {
  id          String      @id @default(uuid())
  
  authorId    String
  author      User        @relation("ReviewAuthor", fields: [authorId], references: [id])
  
  targetId    String
  target      User        @relation("ReviewTarget", fields: [targetId], references: [id])
  
  productId   String?
  product     Product?    @relation(fields: [productId], references: [id])
  
  orderId     String?
  
  rating      Int         // 1-5
  title       String?
  content     String      @db.Text
  
  // Categories
  communication Int?      @default(0)
  quality       Int?        @default(0)
  delivery      Int?        @default(0)
  
  status      ReviewStatus @default(PENDING)
  
  helpful     Int         @default(0)
  
  createdAt   DateTime    @default(now())
  updatedAt   DateTime    @updatedAt
  
  @@index([authorId])
  @@index([targetId])
  @@index([productId])
  @@index([status])
  @@index([rating])
  @@map("reviews")
}

// ==================== SOCIAL FEATURES ====================

model Follower {
  id          String          @id @default(uuid())
  
  exporterId  String
  exporter    ExporterProfile @relation("ExporterFollowers", fields: [exporterId], references: [id], onDelete: Cascade)
  
  userId      String
  
  createdAt   DateTime        @default(now())
  
  @@unique([exporterId, userId])
  @@index([exporterId])
  @@index([userId])
  @@map("followers")
}

model Favorite {
  id          String    @id @default(uuid())
  
  userId      String
  user        User      @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  productId   String
  product     Product   @relation(fields: [productId], references: [id], onDelete: Cascade)
  
  createdAt   DateTime  @default(now())
  
  @@unique([userId, productId])
  @@index([userId])
  @@index([productId])
  @@map("favorites")
}

model WishlistItem {
  id          String    @id @default(uuid())
  
  userId      String
  user        User      @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  productId   String
  product     Product   @relation(fields: [productId], references: [id], onDelete: Cascade)
  
  quantity    Int       @default(1)
  notes       String?
  
  createdAt   DateTime  @default(now())
  
  @@unique([userId, productId])
  @@index([userId])
  @@map("wishlist_items")
}

// ==================== DOCUMENTS ====================

model Document {
  id          String    @id @default(uuid())
  
  userId      String
  user        User      @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  exporterId  String?
  exporter    ExporterProfile? @relation(fields: [exporterId], references: [id])
  
  name        String
  type        String    // contract, invoice, certificate, etc.
  url         String
  size        Int?
  mimeType    String?
  
  metadata    Json?
  
  createdAt   DateTime  @default(now())
  
  @@index([userId])
  @@index([exporterId])
  @@index([type])
  @@map("documents")
}

// ==================== NOTIFICATIONS ====================

model Notification {
  id          String           @id @default(uuid())
  
  userId      String
  user        User               @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  type        NotificationType
  title       String
  message     String
  
  // Action
  actionUrl   String?
  actionText  String?
  
  // Status
  isRead      Boolean            @default(false)
  readAt      DateTime?
  
  // Data
  metadata    Json?
  
  createdAt   DateTime           @default(now())
  
  @@index([userId])
  @@index([isRead])
  @@index([type])
  @@index([createdAt])
  @@map("notifications")
}

// ==================== SHIPPING ADDRESSES ====================

model ShippingAddress {
  id          String    @id @default(uuid())
  
  userId      String
  user        User      @relation(fields: [userId], references: [id], onDelete: Cascade)
  
  label       String?   // Home, Office, etc.
  name        String
  company     String?
  address     String
  city        String
  state       String
  country     String
  postalCode  String
  phone       String?
  
  isDefault   Boolean   @default(false)
  
  createdAt   DateTime  @default(now())
  
  @@index([userId])
  @@map("shipping_addresses")
}

// ==================== BLOG & CONTENT ====================

model BlogPost {
  id          String    @id @default(uuid())
  
  title       String
  slug        String    @unique
  excerpt     String?
  content     String    @db.Text
  
  coverImage  String?
  
  authorId    String?
  
  category    String?
  tags        String[]
  
  status      String    @default("published") // draft, published, archived
  
  viewCount   Int       @default(0)
  
  publishedAt DateTime?
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt
  
  @@index([slug])
  @@index([status])
  @@index([publishedAt])
  @@fulltext([title, content, excerpt])
  @@map("blog_posts")
}

model NewsArticle {
  id          String    @id @default(uuid())
  
  title       String
  slug        String    @unique
  content     String    @db.Text
  summary     String?
  
  coverImage  String?
  source      String?
  sourceUrl   String?
  
  category    String?
  tags        String[]
  
  isFeatured  Boolean   @default(false)
  
  publishedAt DateTime?
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt
  
  @@index([slug])
  @@index([isFeatured])
  @@index([publishedAt])
  @@map("news_articles")
}

model TradeEvent {
  id          String    @id @default(uuid())
  
  title       String
  description String    @db.Text
  
  location    String?
  venue       String?
  
  startDate   DateTime
  endDate     DateTime
  
  image       String?
  
  category    String?
  tags        String[]
  
  isFeatured  Boolean   @default(false)
  status      String    @default("upcoming") // upcoming, ongoing, past, cancelled
  
  attendees   Int       @default(0)
  maxAttendees Int?
  
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt
  
  @@index([status])
  @@index([startDate])
  @@index([isFeatured])
  @@map("trade_events")
}

// ==================== COUNTRIES & REGIONS ====================

model Country {
  id          String    @id @default(uuid())
  
  name        String    @unique
  code        String    @unique // ISO 3166-1 alpha-2
  code3       String?   @unique // ISO 3166-1 alpha-3
  
  continent   String?
  region      String?
  
  flag        String?
  
  currency    String?
  currencyCode String?
  
  phoneCode   String?
  
  isActive    Boolean   @default(true)
  
  exporterCount Int     @default(0)
  buyerCount    Int     @default(0)
  
  createdAt   DateTime  @default(now())
  
  @@index([code])
  @@index([continent])
  @@map("countries")
}

// ==================== AUDIT LOGS ====================

model AuditLog {
  id          String      @id @default(uuid())
  
  userId      String?
  user        User?       @relation(fields: [userId], references: [id])
  
  action      AuditAction
  entity      String      // table name
  entityId    String?
  
  oldValue    Json?
  newValue    Json?
  
  ipAddress   String?
  userAgent   String?
  
  createdAt   DateTime    @default(now())
  
  @@index([userId])
  @@index([action])
  @@index([entity])
  @@index([createdAt])
  @@map("audit_logs")
}

// ==================== SYSTEM SETTINGS ====================

model SystemSetting {
  id          String    @id @default(uuid())
  
  key         String    @unique
  value       Json
  description String?
  
  updatedAt   DateTime  @updatedAt
  
  @@map("system_settings")
}

// ==================== ADS & PROMOTIONS ====================

model Ad {
  id          String    @id @default(uuid())
  
  title       String
  type        String    // banner, sidebar, popup, sponsored
  
  image       String?
  content     String?
  link        String?
  
  position    String?
  
  startDate   DateTime
  endDate     DateTime
  
  impressions Int       @default(0)
  clicks      Int       @default(0)
  
  isActive    Boolean   @default(true)
  
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt
  
  @@index([isActive])
  @@index([startDate, endDate])
  @@map("ads")
}

// ==================== SUPPORT TICKETS ====================

model SupportTicket {
  id          String    @id @default(uuid())
  
  userId      String
  
  subject     String
  description String    @db.Text
  
  category    String?
  priority    String    @default("medium") // low, medium, high, urgent
  status      String    @default("open") // open, in_progress, resolved, closed
  
  assignedTo  String?
  
  createdAt   DateTime  @default(now())
  updatedAt   DateTime  @updatedAt
  resolvedAt  DateTime?
  
  @@index([userId])
  @@index([status])
  @@index([priority])
  @@map("support_tickets")
}

model TicketReply {
  id          String    @id @default(uuid())
  
  ticketId    String
  
  userId      String
  
  message     String    @db.Text
  attachments String[]
  
  isInternal  Boolean   @default(false)
  
  createdAt   DateTime  @default(now())
  
  @@index([ticketId])
  @@map("ticket_replies")
}
'''

with open("/mnt/agents/output/global-export-connect/prisma/schema.prisma", "w") as f:
    f.write(prisma_schema)

print("✅ Prisma schema created with 30+ models!")
print("Models: User, Session, OAuthAccount, ExporterProfile, BuyerProfile, AdminProfile,")
print("Category, Product, Order, Quotation, TradeLead, Message, Meeting, Shipping,")
print("Subscription, Payment, Review, Follower, Favorite, BlogPost, NewsArticle,")
print("TradeEvent, Country, AuditLog, SupportTicket, and more...")
