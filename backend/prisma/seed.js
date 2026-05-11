const { PrismaClient } = require('@prisma/client');
const bcrypt = require('bcryptjs');

const prisma = new PrismaClient();

async function main() {
  console.log('Seeding database...');

  // Idempotent: agar oldin seed bo'lgan bo'lsa, qayta seed qilmaslik
  const existingRoomsCount = await prisma.room.count();
  if (existingRoomsCount > 0) {
    console.log(`Database already seeded (${existingRoomsCount} rooms found). Skipping.`);
    return;
  }

  // Users
  const adminPassword = await bcrypt.hash('admin123', 12);
  const demoPassword = await bcrypt.hash('demo123', 12);

  const admin = await prisma.user.upsert({
    where: { email: 'admin@smarthome.uz' },
    update: {},
    create: {
      name: 'Admin',
      email: 'admin@smarthome.uz',
      password: adminPassword,
      role: 'ADMIN',
      theme: 'dark',
    },
  });

  const demo = await prisma.user.upsert({
    where: { email: 'demo@smarthome.uz' },
    update: {},
    create: {
      name: 'Adhamjon Sahobiddinov',
      email: 'demo@smarthome.uz',
      password: demoPassword,
      role: 'USER',
      theme: 'dark',
    },
  });

  // Rooms
  const roomsData = [
    { name: 'Yotoqxona', icon: 'mdi-bed', floor: 2, description: 'Asosiy yotoq xonasi' },
    { name: 'Mehmonxona', icon: 'mdi-sofa', floor: 1, description: 'Mehmonlar uchun xona' },
    { name: 'Oshxona', icon: 'mdi-silverware-fork-knife', floor: 1, description: 'Oshxona va ovqatlanish joyi' },
    { name: 'Hammom', icon: 'mdi-shower', floor: 1, description: 'Hammom va yuvinish xonasi' },
    { name: 'Hovli', icon: 'mdi-tree', floor: 1, description: 'Tashqi hovli va bog\'' },
  ];

  const rooms = [];
  for (const data of roomsData) {
    const room = await prisma.room.create({
      data: { ...data, userId: demo.id },
    });
    rooms.push(room);
  }

  // Devices
  const devicesData = [
    // Yotoqxona
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 22.5, minValue: -40, maxValue: 80, threshold: 35, pin: 4, roomId: rooms[0].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 55, minValue: 0, maxValue: 100, threshold: 80, pin: 5, roomId: rooms[0].id },
    { name: 'Asosiy yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: true, pin: 17, roomId: rooms[0].id },
    { name: 'Konditsioner', type: 'ACTUATOR', category: 'THERMOSTAT', unit: '°C', value: 24, minValue: 16, maxValue: 30, pin: 27, roomId: rooms[0].id },

    // Mehmonxona
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 23, minValue: -40, maxValue: 80, threshold: 35, pin: 6, roomId: rooms[1].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 50, minValue: 0, maxValue: 100, threshold: 80, pin: 7, roomId: rooms[1].id },
    { name: 'Yorug\'lik sensori', type: 'SENSOR', category: 'LIGHT', unit: 'lux', value: 450, minValue: 0, maxValue: 65535, threshold: null, pin: 8, roomId: rooms[1].id },
    { name: 'Harakat sensori', type: 'SENSOR', category: 'MOTION', unit: '', value: 0, valueBool: false, pin: 22, roomId: rooms[1].id },
    { name: 'Asosiy yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: false, pin: 23, roomId: rooms[1].id },
    { name: 'Konditsioner', type: 'ACTUATOR', category: 'THERMOSTAT', unit: '°C', value: 22, minValue: 16, maxValue: 30, pin: 24, roomId: rooms[1].id },

    // Oshxona
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 25, minValue: -40, maxValue: 80, threshold: 40, pin: 9, roomId: rooms[2].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 60, minValue: 0, maxValue: 100, threshold: 85, pin: 10, roomId: rooms[2].id },
    { name: 'Yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: true, pin: 25, roomId: rooms[2].id },

    // Hammom
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 26, minValue: -40, maxValue: 80, threshold: 38, pin: 11, roomId: rooms[3].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 75, minValue: 0, maxValue: 100, threshold: 90, pin: 12, roomId: rooms[3].id },
    { name: 'Yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: false, pin: 26, roomId: rooms[3].id },

    // Hovli
    { name: 'Tashqi harorat', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 18, minValue: -40, maxValue: 80, threshold: 42, pin: 13, roomId: rooms[4].id },
    { name: 'Yorug\'lik sensori', type: 'SENSOR', category: 'LIGHT', unit: 'lux', value: 1200, minValue: 0, maxValue: 65535, threshold: null, pin: 14, roomId: rooms[4].id },
    { name: 'Harakat sensori', type: 'SENSOR', category: 'MOTION', unit: '', value: 0, valueBool: false, pin: 15, roomId: rooms[4].id },
    { name: 'Hovli chiroqlari', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: false, pin: 16, roomId: rooms[4].id },
  ];

  const devices = [];
  for (const data of devicesData) {
    const device = await prisma.device.create({
      data: { ...data, userId: demo.id },
    });
    devices.push(device);
  }

  // Automations
  const tempSensorYotoq = devices.find((d) => d.category === 'TEMPERATURE' && d.roomId === rooms[0].id);
  const conditionerYotoq = devices.find((d) => d.category === 'THERMOSTAT' && d.roomId === rooms[0].id);
  const motionMehmon = devices.find((d) => d.category === 'MOTION' && d.roomId === rooms[1].id);
  const lightMehmon = devices.find((d) => d.category === 'RELAY' && d.roomId === rooms[1].id);

  if (tempSensorYotoq && conditionerYotoq) {
    await prisma.automation.create({
      data: {
        name: 'Issiq bo\'lganda konditsionerni yoq',
        userId: demo.id,
        triggerType: 'SENSOR',
        triggerDeviceId: tempSensorYotoq.id,
        condition: 'GT',
        triggerValue: 30,
        actionDeviceId: conditionerYotoq.id,
        actionCommand: 'on',
      },
    });
  }

  if (motionMehmon && lightMehmon) {
    await prisma.automation.create({
      data: {
        name: 'Harakat sezilganda chiroqni yoq',
        userId: demo.id,
        triggerType: 'SENSOR',
        triggerDeviceId: motionMehmon.id,
        condition: 'EQ',
        triggerValue: 1,
        actionDeviceId: lightMehmon.id,
        actionCommand: 'on',
      },
    });
  }

  // Notifications
  await prisma.notification.createMany({
    data: [
      {
        userId: demo.id,
        title: 'Tizimga xush kelibsiz!',
        message: 'Smart Home tizimi muvaffaqiyatli ishga tushirildi',
        type: 'SUCCESS',
      },
      {
        userId: demo.id,
        title: 'Hammomda namlik yuqori',
        message: 'Hammom namlik darajasi 90% ga yetdi. Ventilyatorni yoqishni tavsiya qilamiz.',
        type: 'WARNING',
        deviceId: devices.find((d) => d.category === 'HUMIDITY' && d.roomId === rooms[3].id)?.id,
      },
      {
        userId: demo.id,
        title: 'Yangi qurilma ulandi',
        message: 'Hovli harakat sensori muvaffaqiyatli ulandi',
        type: 'INFO',
      },
    ],
  });

  // Generate some historical sensor data (last 24 hours)
  console.log('Generating historical sensor data...');
  const sensorDevices = devices.filter((d) => d.type === 'SENSOR');
  const now = new Date();
  const dataToCreate = [];

  for (const sensor of sensorDevices) {
    for (let i = 480; i >= 0; i--) {
      const timestamp = new Date(now.getTime() - i * 3 * 60 * 1000); // har 3 daqiqa
      let value;
      const hour = timestamp.getHours();

      switch (sensor.category) {
        case 'TEMPERATURE': {
          const base = hour >= 6 && hour < 18 ? 24 : 19;
          value = base + (Math.random() - 0.5) * 4;
          break;
        }
        case 'HUMIDITY': {
          const base = hour >= 6 && hour < 18 ? 50 : 65;
          value = base + (Math.random() - 0.5) * 10;
          break;
        }
        case 'LIGHT':
          value = hour >= 8 && hour < 17 ? 500 + Math.random() * 800 : Math.random() * 50;
          break;
        case 'MOTION':
          value = hour >= 8 && hour < 22 ? (Math.random() < 0.3 ? 1 : 0) : 0;
          break;
        default:
          value = 0;
      }

      dataToCreate.push({
        deviceId: sensor.id,
        value: Math.round(value * 10) / 10,
        timestamp,
      });
    }
  }

  await prisma.sensorData.createMany({ data: dataToCreate });

  console.log(`Seed complete!`);
  console.log(`  Users: 2 (admin@smarthome.uz / admin123, demo@smarthome.uz / demo123)`);
  console.log(`  Rooms: ${rooms.length}`);
  console.log(`  Devices: ${devices.length}`);
  console.log(`  Sensor data points: ${dataToCreate.length}`);
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
