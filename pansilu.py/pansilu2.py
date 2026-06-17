
# 3. Database Seed & Migration Files

seed_ts = '''import { PrismaClient, UserRole, VerificationStatus, SubscriptionTier, ProductStatus, TradeLeadStatus, OrderStatus, Currency } from '@prisma/client';
import bcrypt from 'bcryptjs';

const prisma = new PrismaClient();

async function main() {
  console.log('🌱 Starting database seed...');

  // Clean existing data
  await prisma.$transaction([
    prisma.ticketReply.deleteMany(),
    prisma.supportTicket.deleteMany(),
    prisma.ad.deleteMany(),
    prisma.auditLog.deleteMany(),
    prisma.shippingAddress.deleteMany(),
    prisma.notification.deleteMany(),
    prisma.document.deleteMany(),
    prisma.wishlistItem.deleteMany(),
    prisma.favorite.deleteMany(),
    prisma.follower.deleteMany(),
    prisma.review.deleteMany(),
    prisma.payment.deleteMany(),
    prisma.subscription.deleteMany(),
    prisma.shipping.deleteMany(),
    prisma.orderItem.deleteMany(),
    prisma.order.deleteMany(),
    prisma.quotation.deleteMany(),
    prisma.tradeLead.deleteMany(),
    prisma.message.deleteMany(),
    prisma.conversation.deleteMany(),
    prisma.meeting.deleteMany(),
    prisma.inventoryLog.deleteMany(),
    prisma.productAttribute.deleteMany(),
    prisma.product.deleteMany(),
    prisma.teamMember.deleteMany(),
    prisma.exporterProfile.deleteMany(),
    prisma.buyerProfile.deleteMany(),
    prisma.adminProfile.deleteMany(),
    prisma.session.deleteMany(),
    prisma.oauthAccount.deleteMany(),
    prisma.user.deleteMany(),
    prisma.category.deleteMany(),
    prisma.country.deleteMany(),
    prisma.blogPost.deleteMany(),
    prisma.newsArticle.deleteMany(),
    prisma.tradeEvent.deleteMany(),
    prisma.systemSetting.deleteMany(),
  ]);

  // Hash password
  const hashedPassword = await bcrypt.hash('Admin@123', 12);

  // ==================== SUPER ADMIN ====================
  const superAdmin = await prisma.user.create({
    data: {
      email: 'admin@globalexportconnect.com',
      password: hashedPassword,
      emailVerified: true,
      firstName: 'Super',
      lastName: 'Admin',
      role: UserRole.SUPER_ADMIN,
      status: 'ACTIVE',
      adminProfile: {
        create: {
          department: 'Engineering',
          permissions: ['*'],
        },
      },
    },
  });
  console.log('✅ Super Admin created');

  // ==================== COUNTRIES ====================
  const countries = [
    { name: 'United States', code: 'US', code3: 'USA', continent: 'North America', region: 'Americas', currency: 'US Dollar', currencyCode: 'USD', phoneCode: '+1' },
    { name: 'China', code: 'CN', code3: 'CHN', continent: 'Asia', region: 'Asia', currency: 'Chinese Yuan', currencyCode: 'CNY', phoneCode: '+86' },
    { name: 'Germany', code: 'DE', code3: 'DEU', continent: 'Europe', region: 'Europe', currency: 'Euro', currencyCode: 'EUR', phoneCode: '+49' },
    { name: 'United Kingdom', code: 'GB', code3: 'GBR', continent: 'Europe', region: 'Europe', currency: 'British Pound', currencyCode: 'GBP', phoneCode: '+44' },
    { name: 'Japan', code: 'JP', code3: 'JPN', continent: 'Asia', region: 'Asia', currency: 'Japanese Yen', currencyCode: 'JPY', phoneCode: '+81' },
    { name: 'India', code: 'IN', code3: 'IND', continent: 'Asia', region: 'Asia', currency: 'Indian Rupee', currencyCode: 'INR', phoneCode: '+91' },
    { name: 'Brazil', code: 'BR', code3: 'BRA', continent: 'South America', region: 'Americas', currency: 'Brazilian Real', currencyCode: 'BRL', phoneCode: '+55' },
    { name: 'Canada', code: 'CA', code3: 'CAN', continent: 'North America', region: 'Americas', currency: 'Canadian Dollar', currencyCode: 'CAD', phoneCode: '+1' },
    { name: 'Australia', code: 'AU', code3: 'AUS', continent: 'Oceania', region: 'Oceania', currency: 'Australian Dollar', currencyCode: 'AUD', phoneCode: '+61' },
    { name: 'South Korea', code: 'KR', code3: 'KOR', continent: 'Asia', region: 'Asia', currency: 'South Korean Won', currencyCode: 'KRW', phoneCode: '+82' },
    { name: 'France', code: 'FR', code3: 'FRA', continent: 'Europe', region: 'Europe', currency: 'Euro', currencyCode: 'EUR', phoneCode: '+33' },
    { name: 'Italy', code: 'IT', code3: 'ITA', continent: 'Europe', region: 'Europe', currency: 'Euro', currencyCode: 'EUR', phoneCode: '+39' },
    { name: 'Mexico', code: 'MX', code3: 'MEX', continent: 'North America', region: 'Americas', currency: 'Mexican Peso', currencyCode: 'MXN', phoneCode: '+52' },
    { name: 'Turkey', code: 'TR', code3: 'TUR', continent: 'Asia', region: 'Asia', currency: 'Turkish Lira', currencyCode: 'TRY', phoneCode: '+90' },
    { name: 'United Arab Emirates', code: 'AE', code3: 'ARE', continent: 'Asia', region: 'Middle East', currency: 'UAE Dirham', currencyCode: 'AED', phoneCode: '+971' },
    { name: 'Saudi Arabia', code: 'SA', code3: 'SAU', continent: 'Asia', region: 'Middle East', currency: 'Saudi Riyal', currencyCode: 'SAR', phoneCode: '+966' },
    { name: 'Vietnam', code: 'VN', code3: 'VNM', continent: 'Asia', region: 'Asia', currency: 'Vietnamese Dong', currencyCode: 'VND', phoneCode: '+84' },
    { name: 'Thailand', code: 'TH', code3: 'THA', continent: 'Asia', region: 'Asia', currency: 'Thai Baht', currencyCode: 'THB', phoneCode: '+66' },
    { name: 'Indonesia', code: 'ID', code3: 'IDN', continent: 'Asia', region: 'Asia', currency: 'Indonesian Rupiah', currencyCode: 'IDR', phoneCode: '+62' },
    { name: 'Netherlands', code: 'NL', code3: 'NLD', continent: 'Europe', region: 'Europe', currency: 'Euro', currencyCode: 'EUR', phoneCode: '+31' },
  ];

  await prisma.country.createMany({ data: countries });
  console.log(`✅ ${countries.length} countries seeded`);

  // ==================== CATEGORIES ====================
  const categories = [
    { name: 'Electronics', slug: 'electronics', description: 'Consumer electronics and components', icon: 'Cpu' },
    { name: 'Machinery', slug: 'machinery', description: 'Industrial and manufacturing machinery', icon: 'Cog' },
    { name: 'Textiles & Apparel', slug: 'textiles-apparel', description: 'Fabrics, clothing, and accessories', icon: 'Shirt' },
    { name: 'Automotive', slug: 'automotive', description: 'Vehicles, parts, and accessories', icon: 'Car' },
    { name: 'Chemicals', slug: 'chemicals', description: 'Industrial and specialty chemicals', icon: 'FlaskConical' },
    { name: 'Food & Beverage', slug: 'food-beverage', description: 'Agricultural products and processed foods', icon: 'Apple' },
    { name: 'Construction', slug: 'construction', description: 'Building materials and equipment', icon: 'Building2' },
    { name: 'Medical & Healthcare', slug: 'medical-healthcare', description: 'Medical devices and supplies', icon: 'HeartPulse' },
    { name: 'Energy', slug: 'energy', description: 'Solar, wind, and renewable energy products', icon: 'Zap' },
    { name: 'Furniture', slug: 'furniture', description: 'Home and office furniture', icon: 'Sofa' },
    { name: 'Packaging', slug: 'packaging', description: 'Packaging materials and solutions', icon: 'Package' },
    { name: 'Sports & Recreation', slug: 'sports-recreation', description: 'Sports equipment and outdoor gear', icon: 'Dumbbell' },
  ];

  const createdCategories = [];
  for (const cat of categories) {
    const created = await prisma.category.create({ data: cat });
    createdCategories.push(created);
  }
  console.log(`✅ ${categories.length} categories seeded`);

  // Sub-categories
  const subCategories = [
    { name: 'Smartphones', slug: 'smartphones', description: 'Mobile phones and accessories', parentId: createdCategories[0].id },
    { name: 'Laptops & Computers', slug: 'laptops-computers', description: 'Computing devices', parentId: createdCategories[0].id },
    { name: 'LED Lighting', slug: 'led-lighting', description: 'LED products and solutions', parentId: createdCategories[0].id },
    { name: 'CNC Machines', slug: 'cnc-machines', description: 'Computer numerical control machines', parentId: createdCategories[1].id },
    { name: 'Printing Machinery', slug: 'printing-machinery', description: 'Industrial printing equipment', parentId: createdCategories[1].id },
    { name: 'Men\'s Clothing', slug: 'mens-clothing', description: 'Men\'s fashion and apparel', parentId: createdCategories[2].id },
    { name: 'Women\'s Clothing', slug: 'womens-clothing', description: 'Women\'s fashion and apparel', parentId: createdCategories[2].id },
    { name: 'Auto Parts', slug: 'auto-parts', description: 'Vehicle spare parts', parentId: createdCategories[3].id },
    { name: 'Solar Panels', slug: 'solar-panels', description: 'Photovoltaic panels', parentId: createdCategories[8].id },
    { name: 'Office Furniture', slug: 'office-furniture', description: 'Desks, chairs, and storage', parentId: createdCategories[9].id },
  ];

  await prisma.category.createMany({ data: subCategories });
  console.log(`✅ ${subCategories.length} sub-categories seeded`);

  // ==================== SAMPLE EXPORTERS ====================
  const exporters = [
    {
      email: 'shenzhen.tech@globalexportconnect.com',
      firstName: 'Wei',
      lastName: 'Chen',
      companyName: 'Shenzhen Tech Solutions Ltd',
      companySlug: 'shenzhen-tech-solutions',
      country: 'China',
      city: 'Shenzhen',
      businessType: ['Manufacturer', 'Exporter'],
      mainProducts: ['Smartphones', 'Tablets', 'Accessories'],
      yearEstablished: 2008,
      totalEmployees: '500-1000',
      verificationStatus: VerificationStatus.VERIFIED,
      isVerified: true,
      isPremium: true,
      trustScore: 4.8,
    },
    {
      email: 'german.auto@globalexportconnect.com',
      firstName: 'Klaus',
      lastName: 'Mueller',
      companyName: 'Bavarian Auto Parts GmbH',
      companySlug: 'bavarian-auto-parts',
      country: 'Germany',
      city: 'Munich',
      businessType: ['Manufacturer', 'Distributor'],
      mainProducts: ['Auto Parts', 'Engine Components', 'Brake Systems'],
      yearEstablished: 1995,
      totalEmployees: '1000-5000',
      verificationStatus: VerificationStatus.VERIFIED,
      isVerified: true,
      isPremium: true,
      trustScore: 4.9,
    },
    {
      email: 'mumbai.textiles@globalexportconnect.com',
      firstName: 'Priya',
      lastName: 'Sharma',
      companyName: 'Mumbai Textile Exports',
      companySlug: 'mumbai-textile-exports',
      country: 'India',
      city: 'Mumbai',
      businessType: ['Manufacturer', 'Exporter'],
      mainProducts: ['Cotton Fabrics', 'Silk', 'Garments'],
      yearEstablished: 2002,
      totalEmployees: '200-500',
      verificationStatus: VerificationStatus.VERIFIED,
      isVerified: true,
      isPremium: false,
      trustScore: 4.5,
    },
    {
      email: 'seoul.electronics@globalexportconnect.com',
      firstName: 'Min-jae',
      lastName: 'Kim',
      companyName: 'Seoul Electronics Co.',
      companySlug: 'seoul-electronics',
      country: 'South Korea',
      city: 'Seoul',
      businessType: ['Manufacturer'],
      mainProducts: ['Semiconductors', 'Displays', 'Components'],
      yearEstablished: 1998,
      totalEmployees: '5000+',
      verificationStatus: VerificationStatus.VERIFIED,
      isVerified: true,
      isPremium: true,
      trustScore: 4.9,
    },
    {
      email: 'dubai.trading@globalexportconnect.com',
      firstName: 'Ahmed',
      lastName: 'Al-Rashid',
      companyName: 'Dubai Global Trading LLC',
      companySlug: 'dubai-global-trading',
      country: 'United Arab Emirates',
      city: 'Dubai',
      businessType: ['Trading Company', 'Distributor'],
      mainProducts: ['Petrochemicals', 'Plastics', 'Metals'],
      yearEstablished: 2010,
      totalEmployees: '50-200',
      verificationStatus: VerificationStatus.PENDING,
      isVerified: false,
      isPremium: false,
      trustScore: 3.8,
    },
  ];

  for (const exp of exporters) {
    const user = await prisma.user.create({
      data: {
        email: exp.email,
        password: hashedPassword,
        emailVerified: true,
        firstName: exp.firstName,
        lastName: exp.lastName,
        role: UserRole.EXPORTER,
        status: 'ACTIVE',
        exporterProfile: {
          create: {
            companyName: exp.companyName,
            companySlug: exp.companySlug,
            companyDescription: `${exp.companyName} is a leading ${exp.businessType.join(' and ')} specializing in ${exp.mainProducts.join(', ')}. Established in ${exp.yearEstablished}, we serve clients worldwide with premium quality products.`,
            yearEstablished: exp.yearEstablished,
            totalEmployees: exp.totalEmployees,
            businessType: exp.businessType,
            mainProducts: exp.mainProducts,
            country: exp.country,
            city: exp.city,
            verificationStatus: exp.verificationStatus,
            isVerified: exp.isVerified,
            isPremium: exp.isPremium,
            trustScore: exp.trustScore,
            responseRate: Math.random() * 20 + 80,
            website: `https://www.${exp.companySlug.replace(/-/g, '')}.com`,
          },
        },
        subscription: {
          create: {
            tier: exp.isPremium ? SubscriptionTier.GOLD : SubscriptionTier.FREE,
            status: 'ACTIVE',
            currentPeriodStart: new Date(),
            currentPeriodEnd: new Date(Date.now() + 365 * 24 * 60 * 60 * 1000),
          },
        },
      },
    });
    console.log(`✅ Exporter created: ${exp.companyName}`);
  }

  // ==================== SAMPLE BUYERS ====================
  const buyers = [
    {
      email: 'john.importer@globalexportconnect.com',
      firstName: 'John',
      lastName: 'Smith',
      companyName: 'Smith Import Group',
      companyType: 'Distributor',
      industry: 'Electronics',
      country: 'United States',
      city: 'New York',
    },
    {
      email: 'marie.retail@globalexportconnect.com',
      firstName: 'Marie',
      lastName: 'Dubois',
      companyName: 'Dubois Retail SA',
      companyType: 'Retailer',
      industry: 'Textiles & Apparel',
      country: 'France',
      city: 'Paris',
    },
    {
      email: 'takeshi.trading@globalexportconnect.com',
      firstName: 'Takeshi',
      lastName: 'Yamamoto',
      companyName: 'Yamamoto Trading Corp',
      companyType: 'Trading Company',
      industry: 'Automotive',
      country: 'Japan',
      city: 'Tokyo',
    },
  ];

  for (const buyer of buyers) {
    await prisma.user.create({
      data: {
        email: buyer.email,
        password: hashedPassword,
        emailVerified: true,
        firstName: buyer.firstName,
        lastName: buyer.lastName,
        role: UserRole.BUYER,
        status: 'ACTIVE',
        buyerProfile: {
          create: {
            companyName: buyer.companyName,
            companyType: buyer.companyType,
            industry: buyer.industry,
            country: buyer.country,
            city: buyer.city,
            productInterests: ['Electronics', 'Machinery'],
            preferredPaymentMethods: ['T/T', 'L/C'],
          },
        },
        subscription: {
          create: {
            tier: SubscriptionTier.PREMIUM,
            status: 'ACTIVE',
            currentPeriodStart: new Date(),
            currentPeriodEnd: new Date(Date.now() + 365 * 24 * 60 * 60 * 1000),
          },
        },
      },
    });
    console.log(`✅ Buyer created: ${buyer.companyName}`);
  }

  // ==================== SAMPLE PRODUCTS ====================
  const exporterProfiles = await prisma.exporterProfile.findMany();
  const allCategories = await prisma.category.findMany();

  const products = [
    {
      name: 'iPhone 15 Pro Max Compatible Screen',
      description: 'High-quality OLED replacement screen for iPhone 15 Pro Max. Perfect color accuracy, touch sensitivity, and durability.',
      price: 89.99,
      moq: 50,
      moqUnit: 'pieces',
      category: 'smartphones',
      exporterIndex: 0,
      specs: { resolution: '2796 x 1290', brightness: '1000 nits', material: 'OLED' },
      certifications: ['CE', 'FCC', 'RoHS'],
      countryOfOrigin: 'China',
      leadTime: '7-15 days',
    },
    {
      name: 'Industrial CNC Milling Machine VMC-850',
      description: 'Vertical machining center with 850mm X-axis travel. High precision, rigid structure, perfect for metalworking.',
      price: 45000.00,
      moq: 1,
      moqUnit: 'unit',
      category: 'cnc-machines',
      exporterIndex: 1,
      specs: { 'x-axis': '850mm', 'spindle-speed': '8000rpm', 'power': '15kW' },
      certifications: ['CE', 'ISO 9001'],
      countryOfOrigin: 'Germany',
      leadTime: '45-60 days',
    },
    {
      name: 'Premium Organic Cotton T-Shirts',
      description: '100% organic cotton t-shirts, GOTS certified. Custom printing available. Various sizes and colors.',
      price: 4.50,
      moq: 500,
      moqUnit: 'pieces',
      category: 'mens-clothing',
      exporterIndex: 2,
      specs: { material: '100% Organic Cotton', weight: '180gsm', sizes: 'XS-3XL' },
      certifications: ['GOTS', 'OEKO-TEX'],
      countryOfOrigin: 'India',
      leadTime: '20-30 days',
    },
    {
      name: 'Automotive Brake Disc Rotors',
      description: 'High-performance brake disc rotors for European vehicles. OEM quality, heat-treated, precision balanced.',
      price: 24.99,
      moq: 100,
      moqUnit: 'pieces',
      category: 'auto-parts',
      exporterIndex: 1,
      specs: { material: 'Cast Iron', diameter: '300mm', 'ventilated': 'Yes' },
      certifications: ['ECE R90', 'ISO/TS 16949'],
      countryOfOrigin: 'Germany',
      leadTime: '15-25 days',
    },
    {
      name: 'High-Efficiency Solar Panels 550W',
      description: 'Monocrystalline PERC solar panels with 21.5% efficiency. 25-year warranty, IEC certified.',
      price: 185.00,
      moq: 100,
      moqUnit: 'pieces',
      category: 'solar-panels',
      exporterIndex: 3,
      specs: { power: '550W', efficiency: '21.5%', dimensions: '2279x1134x35mm' },
      certifications: ['IEC 61215', 'IEC 61730', 'UL 1703'],
      countryOfOrigin: 'South Korea',
      leadTime: '30-45 days',
    },
    {
      name: 'Ergonomic Office Chair Pro',
      description: 'Premium ergonomic office chair with lumbar support, adjustable armrests, and breathable mesh back.',
      price: 299.00,
      moq: 10,
      moqUnit: 'pieces',
      category: 'office-furniture',
      exporterIndex: 0,
      specs: { material: 'Mesh + Aluminum', 'max-load': '150kg', warranty: '5 years' },
      certifications: ['BIFMA', 'ANSI'],
      countryOfOrigin: 'China',
      leadTime: '10-20 days',
    },
    {
      name: 'LED Street Lights 150W',
      description: 'Energy-efficient LED street lighting with smart control. IP65 rated, 50000h lifespan.',
      price: 125.00,
      moq: 20,
      moqUnit: 'pieces',
      category: 'led-lighting',
      exporterIndex: 0,
      specs: { power: '150W', lumen: '18000lm', 'color-temp': '4000K' },
      certifications: ['CE', 'RoHS', 'IP65'],
      countryOfOrigin: 'China',
      leadTime: '7-14 days',
    },
    {
      name: 'Silk Scarves - Hand Painted',
      description: 'Luxurious 100% mulberry silk scarves, hand-painted by artisans. Unique designs, perfect for boutiques.',
      price: 35.00,
      moq: 100,
      moqUnit: 'pieces',
      category: 'womens-clothing',
      exporterIndex: 2,
      specs: { material: '100% Mulberry Silk', size: '90x90cm', technique: 'Hand Painted' },
      certifications: ['OEKO-TEX', 'Silk Mark'],
      countryOfOrigin: 'India',
      leadTime: '25-35 days',
    },
  ];

  for (const prod of products) {
    const category = allCategories.find(c => c.slug === prod.category);
    if (!category) continue;

    await prisma.product.create({
      data: {
        exporterId: exporterProfiles[prod.exporterIndex].id,
        categoryId: category.id,
        name: prod.name,
        slug: prod.name.toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/(^-|-$)/g, ''),
        description: prod.description,
        shortDescription: prod.description.substring(0, 150) + '...',
        price: prod.price,
        currency: Currency.USD,
        moq: prod.moq,
        moqUnit: prod.moqUnit,
        specifications: prod.specs,
        certifications: prod.certifications,
        countryOfOrigin: prod.countryOfOrigin,
        leadTime: prod.leadTime,
        status: ProductStatus.ACTIVE,
        featured: Math.random() > 0.5,
        images: [
          `https://images.unsplash.com/photo-${Math.random().toString(36).substring(7)}?w=800`,
          `https://images.unsplash.com/photo-${Math.random().toString(36).substring(7)}?w=800`,
        ],
        thumbnail: `https://images.unsplash.com/photo-${Math.random().toString(36).substring(7)}?w=400`,
      },
    });
  }
  console.log(`✅ ${products.length} products seeded`);

  // ==================== SAMPLE TRADE LEADS ====================
  const buyerProfiles = await prisma.buyerProfile.findMany();

  const tradeLeads = [
    {
      title: 'Looking for LED Panel Lights - 5000 pieces',
      description: 'We need high-quality LED panel lights for office buildings. Must be CE certified with 5-year warranty.',
      type: 'BUYING_REQUEST',
      buyerIndex: 0,
      category: 'led-lighting',
      quantity: 5000,
      quantityUnit: 'pieces',
      targetPrice: 45.00,
      preferredOrigin: ['China', 'South Korea'],
      certifications: ['CE', 'RoHS'],
      deliveryTerms: ['FOB', 'CIF'],
      paymentTerms: ['T/T', 'L/C'],
    },
    {
      title: 'Seeking Organic Cotton Suppliers',
      description: 'European retailer looking for GOTS certified organic cotton suppliers for our new sustainable clothing line.',
      type: 'BUYING_REQUEST',
      buyerIndex: 1,
      category: 'mens-clothing',
      quantity: 10000,
      quantityUnit: 'meters',
      targetPrice: 8.50,
      preferredOrigin: ['India', 'Turkey'],
      certifications: ['GOTS', 'OEKO-TEX'],
      deliveryTerms: ['CIF', 'DDP'],
      paymentTerms: ['L/C at sight'],
    },
    {
      title: 'Automotive Brake Pads - OEM Quality',
      description: 'Japanese auto parts distributor seeking OEM quality brake pads for European vehicles. Annual contract.',
      type: 'BUYING_REQUEST',
      buyerIndex: 2,
      category: 'auto-parts',
      quantity: 50000,
      quantityUnit: 'sets',
      targetPrice: 18.00,
      preferredOrigin: ['Germany', 'Japan'],
      certifications: ['ECE R90', 'ISO/TS 16949'],
      deliveryTerms: ['FOB', 'CIF'],
      paymentTerms: ['T/T 30/70', 'L/C'],
    },
  ];

  for (const lead of tradeLeads) {
    const category = allCategories.find(c => c.slug === lead.category);
    if (!category) continue;

    await prisma.tradeLead.create({
      data: {
        buyerId: buyerProfiles[lead.buyerIndex]?.id,
        type: lead.type as any,
        title: lead.title,
        description: lead.description,
        categoryId: category.id,
        productName: lead.title,
        quantity: lead.quantity,
        quantityUnit: lead.quantityUnit,
        targetPrice: lead.targetPrice,
        currency: Currency.USD,
        preferredOrigin: lead.preferredOrigin,
        certifications: lead.certifications,
        deliveryTerms: lead.deliveryTerms,
        paymentTerms: lead.paymentTerms,
        status: TradeLeadStatus.OPEN,
        validUntil: new Date(Date.now() + 30 * 24 * 60 * 60 * 1000),
      },
    });
  }
  console.log(`✅ ${tradeLeads.length} trade leads seeded`);

  // ==================== BLOG POSTS ====================
  const blogPosts = [
    {
      title: 'Top 10 Export Markets for 2026',
      slug: 'top-10-export-markets-2026',
      excerpt: 'Discover the fastest-growing export markets and opportunities for international trade in 2026.',
      content: 'The global trade landscape continues to evolve...',
      category: 'Market Analysis',
      tags: ['export', 'markets', '2026', 'trends'],
      publishedAt: new Date(),
    },
    {
      title: 'How to Verify Chinese Suppliers',
      slug: 'how-to-verify-chinese-suppliers',
      excerpt: 'A comprehensive guide to vetting and verifying suppliers from China.',
      content: 'When sourcing from China, verification is crucial...',
      category: 'Sourcing Guide',
      tags: ['china', 'verification', 'suppliers', 'due-diligence'],
      publishedAt: new Date(),
    },
    {
      title: 'Understanding Incoterms 2025',
      slug: 'understanding-incoterms-2025',
      excerpt: 'Master international commercial terms for smoother global trade operations.',
      content: 'Incoterms define the responsibilities of buyers and sellers...',
      category: 'Trade Knowledge',
      tags: ['incoterms', 'shipping', 'logistics', 'trade'],
      publishedAt: new Date(),
    },
  ];

  await prisma.blogPost.createMany({ data: blogPosts });
  console.log(`✅ ${blogPosts.length} blog posts seeded`);

  // ==================== NEWS ARTICLES ====================
  const newsArticles = [
    {
      title: 'Global Trade Reaches $32 Trillion in 2025',
      slug: 'global-trade-32-trillion-2025',
      content: 'International trade volume has reached unprecedented levels...',
      summary: 'World trade organization reports record-breaking trade figures.',
      category: 'Trade News',
      isFeatured: true,
      publishedAt: new Date(),
    },
    {
      title: 'New EU Import Regulations Effective January 2026',
      slug: 'new-eu-import-regulations-2026',
      content: 'The European Union has announced new import compliance requirements...',
      summary: 'Exporters to EU must comply with updated documentation standards.',
      category: 'Regulations',
      isFeatured: false,
      publishedAt: new Date(),
    },
  ];

  await prisma.newsArticle.createMany({ data: newsArticles });
  console.log(`✅ ${newsArticles.length} news articles seeded`);

  // ==================== TRADE EVENTS ====================
  const tradeEvents = [
    {
      title: 'Canton Fair 2026 - Spring Edition',
      description: 'The largest trade fair in China, featuring electronics, machinery, and consumer goods.',
      location: 'Guangzhou, China',
      venue: 'Canton Fair Complex',
      startDate: new Date('2026-04-15'),
      endDate: new Date('2026-04-19'),
      category: 'Trade Show',
      isFeatured: true,
    },
    {
      title: 'Hannover Messe 2026',
      description: 'World\'s leading trade fair for industrial technology and automation.',
      location: 'Hannover, Germany',
      venue: 'Hannover Exhibition Grounds',
      startDate: new Date('2026-04-20'),
      endDate: new Date('2026-04-24'),
      category: 'Industrial',
      isFeatured: true,
    },
    {
      title: 'Global Export Connect Virtual Summit',
      description: 'Join industry leaders for insights on the future of B2B e-commerce and global trade.',
      location: 'Virtual',
      venue: 'Online Platform',
      startDate: new Date('2026-03-15'),
      endDate: new Date('2026-03-17'),
      category: 'Conference',
      isFeatured: true,
    },
  ];

  await prisma.tradeEvent.createMany({ data: tradeEvents });
  console.log(`✅ ${tradeEvents.length} trade events seeded`);

  // ==================== SYSTEM SETTINGS ====================
  const settings = [
    { key: 'site_name', value: 'Global Export Connect', description: 'Platform name' },
    { key: 'site_description', value: 'The world\'s leading B2B marketplace', description: 'Meta description' },
    { key: 'maintenance_mode', value: false, description: 'Enable maintenance mode' },
    { key: 'registration_enabled', value: true, description: 'Allow new registrations' },
    { key: 'default_currency', value: 'USD', description: 'Default platform currency' },
    { key: 'commission_rate', value: 2.5, description: 'Platform commission percentage' },
    { key: 'free_plan_product_limit', value: 50, description: 'Max products for free plan' },
    { key: 'premium_plan_product_limit', value: 500, description: 'Max products for premium plan' },
    { key: 'gold_plan_product_limit', value: 5000, description: 'Max products for gold plan' },
    { key: 'enterprise_plan_product_limit', value: -1, description: 'Max products for enterprise plan (-1 = unlimited)' },
  ];

  for (const setting of settings) {
    await prisma.systemSetting.create({ data: setting });
  }
  console.log(`✅ ${settings.length} system settings seeded`);

  console.log('\\n🎉 Database seeding completed successfully!');
  console.log('\\nSample credentials:');
  console.log('  Super Admin: admin@globalexportconnect.com / Admin@123');
  console.log('  Exporters: shenzhen.tech@globalexportconnect.com / Admin@123');
  console.log('  Buyers: john.importer@globalexportconnect.com / Admin@123');
}

main()
  .catch((e) => {
    console.error('❌ Seed failed:', e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
'''

with open("/mnt/agents/output/global-export-connect/prisma/seed.ts", "w") as f:
    f.write(seed_ts)

# Migration file
migration_sql = '''-- CreateEnum
CREATE TYPE "UserRole" AS ENUM ('SUPER_ADMIN', 'ADMIN', 'MODERATOR', 'EXPORTER', 'BUYER', 'SUPPORT');

-- CreateEnum
CREATE TYPE "UserStatus" AS ENUM ('ACTIVE', 'INACTIVE', 'SUSPENDED', 'PENDING_VERIFICATION', 'BANNED');

-- CreateEnum
CREATE TYPE "VerificationStatus" AS ENUM ('UNVERIFIED', 'PENDING', 'VERIFIED', 'REJECTED');

-- CreateEnum
CREATE TYPE "SubscriptionTier" AS ENUM ('FREE', 'PREMIUM', 'GOLD', 'ENTERPRISE');

-- CreateEnum
CREATE TYPE "SubscriptionStatus" AS ENUM ('ACTIVE', 'CANCELLED', 'EXPIRED', 'PENDING', 'TRIAL');

-- CreateEnum
CREATE TYPE "OrderStatus" AS ENUM ('PENDING', 'CONFIRMED', 'PROCESSING', 'SHIPPED', 'DELIVERED', 'CANCELLED', 'REFUNDED', 'DISPUTED');

-- CreateEnum
CREATE TYPE "PaymentStatus" AS ENUM ('PENDING', 'COMPLETED', 'FAILED', 'REFUNDED', 'PARTIALLY_REFUNDED');

-- CreateEnum
CREATE TYPE "QuotationStatus" AS ENUM ('DRAFT', 'SENT', 'ACCEPTED', 'REJECTED', 'EXPIRED', 'NEGOTIATING');

-- CreateEnum
CREATE TYPE "TradeLeadStatus" AS ENUM ('OPEN', 'CLOSED', 'EXPIRED', 'IN_PROGRESS');

-- CreateEnum
CREATE TYPE "TradeLeadType" AS ENUM ('BUYING_REQUEST', 'SELLING_OFFER');

-- CreateEnum
CREATE TYPE "MessageType" AS ENUM ('TEXT', 'IMAGE', 'FILE', 'VOICE', 'VIDEO', 'SYSTEM');

-- CreateEnum
CREATE TYPE "MeetingStatus" AS ENUM ('SCHEDULED', 'ONGOING', 'COMPLETED', 'CANCELLED', 'MISSED');

-- CreateEnum
CREATE TYPE "MeetingType" AS ENUM ('VIDEO', 'VOICE');

-- CreateEnum
CREATE TYPE "ShippingStatus" AS ENUM ('PENDING', 'PICKED_UP', 'IN_TRANSIT', 'OUT_FOR_DELIVERY', 'DELIVERED', 'EXCEPTION');

-- CreateEnum
CREATE TYPE "ShippingCarrier" AS ENUM ('DHL', 'FEDEX', 'UPS', 'EMS', 'CONTAINER', 'OTHER');

-- CreateEnum
CREATE TYPE "NotificationType" AS ENUM ('MESSAGE', 'ORDER', 'QUOTATION', 'VERIFICATION', 'SYSTEM', 'PROMOTION', 'SHIPPING', 'REVIEW', 'FOLLOW', 'MEETING');

-- CreateEnum
CREATE TYPE "AuditAction" AS ENUM ('CREATE', 'UPDATE', 'DELETE', 'LOGIN', 'LOGOUT', 'EXPORT', 'IMPORT', 'VERIFY', 'SUSPEND', 'DELETE_ACCOUNT');

-- CreateEnum
CREATE TYPE "Currency" AS ENUM ('USD', 'EUR', 'GBP', 'CNY', 'JPY', 'AUD', 'CAD', 'INR', 'AED', 'SAR');

-- CreateEnum
CREATE TYPE "ProductStatus" AS ENUM ('DRAFT', 'ACTIVE', 'INACTIVE', 'OUT_OF_STOCK', 'DISCONTINUED');

-- CreateEnum
CREATE TYPE "ReviewStatus" AS ENUM ('PENDING', 'APPROVED', 'REJECTED');

-- Enable extensions
CREATE EXTENSION IF NOT EXISTS "pgcrypto";
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";
CREATE EXTENSION IF NOT EXISTS "pg_trgm";
'''

with open("/mnt/agents/output/global-export-connect/prisma/migrations/0_init/migration.sql", "w") as f:
    f.write(migration_sql)

print("✅ Seed file and migration created!")
