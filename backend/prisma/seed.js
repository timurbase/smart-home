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
    { name: 'Yotoqxona', icon: 'mdi-bed', floor: 2, description: 'Asosiy yotoq xonasi', area: 18, volume: 48, thermalCoeff: 0.1, comfortMin: 20, comfortMax: 25, criticalMax: 29 },
    { name: 'Mehmonxona', icon: 'mdi-sofa', floor: 1, description: 'Mehmonlar uchun xona', area: 28, volume: 76, thermalCoeff: 0.12, comfortMin: 20, comfortMax: 26, criticalMax: 30 },
    { name: 'Oshxona', icon: 'mdi-silverware-fork-knife', floor: 1, description: 'Oshxona va ovqatlanish joyi', area: 16, volume: 43, thermalCoeff: 0.16, comfortMin: 19, comfortMax: 27, criticalMax: 31 },
    { name: 'Hammom', icon: 'mdi-shower', floor: 1, description: 'Hammom va yuvinish xonasi', area: 8, volume: 22, thermalCoeff: 0.18, comfortMin: 21, comfortMax: 28, criticalMax: 32 },
    { name: 'Hovli', icon: 'mdi-tree', floor: 1, description: 'Tashqi hovli va bog\'', area: 35, volume: 90, thermalCoeff: 0.24, comfortMin: 15, comfortMax: 30, criticalMax: 38 },
  ];

  const rooms = [];
  for (const data of roomsData) {
    const room = await prisma.room.create({
      data: { ...data, userId: demo.id },
    });
    rooms.push(room);
  }

  const adjacencyPairs = [
    [rooms[1].id, rooms[2].id, 0.18], // Mehmonxona <-> Oshxona
    [rooms[1].id, rooms[3].id, 0.08], // Mehmonxona <-> Hammom
    [rooms[1].id, rooms[4].id, 0.14], // Mehmonxona <-> Hovli
    [rooms[0].id, rooms[1].id, 0.1],  // Yotoqxona <-> Mehmonxona
    [rooms[2].id, rooms[3].id, 0.12], // Oshxona <-> Hammom
  ];

  await prisma.roomAdjacency.createMany({
    data: adjacencyPairs.flatMap(([fromRoomId, toRoomId, coefficient]) => [
      { fromRoomId, toRoomId, coefficient },
      { fromRoomId: toRoomId, toRoomId: fromRoomId, coefficient },
    ]),
  });

  // Devices
  const devicesData = [
    // Yotoqxona
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 22.5, minValue: -40, maxValue: 80, threshold: 29, pin: 4, roomId: rooms[0].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 55, minValue: 0, maxValue: 100, threshold: 80, pin: 5, roomId: rooms[0].id },
    { name: 'Asosiy yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: true, pin: 17, roomId: rooms[0].id },
    { name: 'Konditsioner', type: 'ACTUATOR', category: 'THERMOSTAT', unit: '°C', value: 24, valueBool: false, minValue: 16, maxValue: 30, pin: 27, roomId: rooms[0].id },
    { name: 'Ventilyator', type: 'ACTUATOR', category: 'FAN', unit: '', valueBool: false, pin: 28, roomId: rooms[0].id },

    // Mehmonxona
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 23, minValue: -40, maxValue: 80, threshold: 30, pin: 6, roomId: rooms[1].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 50, minValue: 0, maxValue: 100, threshold: 80, pin: 7, roomId: rooms[1].id },
    { name: 'Yorug\'lik sensori', type: 'SENSOR', category: 'LIGHT', unit: 'lux', value: 450, minValue: 0, maxValue: 65535, threshold: null, pin: 8, roomId: rooms[1].id },
    { name: 'Harakat sensori', type: 'SENSOR', category: 'MOTION', unit: '', value: 0, valueBool: false, pin: 22, roomId: rooms[1].id },
    { name: 'Asosiy yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: false, pin: 23, roomId: rooms[1].id },
    { name: 'Konditsioner', type: 'ACTUATOR', category: 'THERMOSTAT', unit: '°C', value: 22, valueBool: false, minValue: 16, maxValue: 30, pin: 24, roomId: rooms[1].id },
    { name: 'Ventilyator', type: 'ACTUATOR', category: 'FAN', unit: '', valueBool: false, pin: 29, roomId: rooms[1].id },

    // Oshxona
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 25, minValue: -40, maxValue: 80, threshold: 31, pin: 9, roomId: rooms[2].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 60, minValue: 0, maxValue: 100, threshold: 85, pin: 10, roomId: rooms[2].id },
    { name: 'Yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: true, pin: 25, roomId: rooms[2].id },
    { name: 'Ventilyator', type: 'ACTUATOR', category: 'FAN', unit: '', valueBool: false, pin: 30, roomId: rooms[2].id },

    // Hammom
    { name: 'Harorat sensori', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 26, minValue: -40, maxValue: 80, threshold: 32, pin: 11, roomId: rooms[3].id },
    { name: 'Namlik sensori', type: 'SENSOR', category: 'HUMIDITY', unit: '%', value: 75, minValue: 0, maxValue: 100, threshold: 90, pin: 12, roomId: rooms[3].id },
    { name: 'Yoritgich', type: 'ACTUATOR', category: 'RELAY', unit: '', valueBool: false, pin: 26, roomId: rooms[3].id },
    { name: 'Ventilyator', type: 'ACTUATOR', category: 'FAN', unit: '', valueBool: false, pin: 31, roomId: rooms[3].id },

    // Hovli
    { name: 'Tashqi harorat', type: 'SENSOR', category: 'TEMPERATURE', unit: '°C', value: 18, minValue: -40, maxValue: 80, threshold: 38, pin: 13, roomId: rooms[4].id },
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
  const conditionerMehmon = devices.find((d) => d.category === 'THERMOSTAT' && d.roomId === rooms[1].id);
  const fanOshxona = devices.find((d) => d.category === 'FAN' && d.roomId === rooms[2].id);
  const fanHammom = devices.find((d) => d.category === 'FAN' && d.roomId === rooms[3].id);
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
        triggerValue: 29,
        actionDeviceId: conditionerYotoq.id,
        actionCommand: 'on',
      },
    });
  }

  if (conditionerMehmon) {
    await prisma.automation.create({
      data: {
        name: 'Mehmonxona juda issiq bo\'lsa konditsionerni yoq',
        userId: demo.id,
        triggerType: 'HEAT_STATUS',
        triggerRoomId: rooms[1].id,
        condition: 'EQ',
        heatStatus: 'VERY_HOT',
        actionDeviceId: conditionerMehmon.id,
        actionCommand: 'on',
      },
    });
  }

  if (fanOshxona) {
    await prisma.automation.create({
      data: {
        name: 'Oshxona issiq bo\'lsa ventilyatorni yoq',
        userId: demo.id,
        triggerType: 'HEAT_STATUS',
        triggerRoomId: rooms[2].id,
        condition: 'IN',
        heatStatus: 'HOT,VERY_HOT',
        actionDeviceId: fanOshxona.id,
        actionCommand: 'on',
      },
    });
  }

  if (fanHammom) {
    await prisma.automation.create({
      data: {
        name: 'Hammom juda issiq bo\'lsa ventilyatorni yoq',
        userId: demo.id,
        triggerType: 'HEAT_STATUS',
        triggerRoomId: rooms[3].id,
        condition: 'EQ',
        heatStatus: 'VERY_HOT',
        actionDeviceId: fanHammom.id,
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

  const heatSnapshots = [];
  for (const room of rooms) {
    const tempSensor = sensorDevices.find((sensor) => sensor.category === 'TEMPERATURE' && sensor.roomId === room.id);
    if (!tempSensor) continue;

    for (let i = 48; i >= 0; i--) {
      const timestamp = new Date(now.getTime() - i * 30 * 60 * 1000);
      const hour = timestamp.getHours();
      const dayBase = room.name === 'Hovli' ? 28 : 24;
      const nightBase = room.name === 'Hovli' ? 18 : 20;
      const base = hour >= 8 && hour < 18 ? dayBase : nightBase;
      const roomOffset = (room.thermalCoeff || 0.12) * 8;
      const temperature = Math.round((base + roomOffset + (Math.random() - 0.5) * 3) * 10) / 10;
      const status = temperature < room.comfortMin
        ? 'COLD'
        : temperature <= room.comfortMax
          ? 'NORMAL'
          : temperature <= room.criticalMax
            ? 'HOT'
            : 'VERY_HOT';

      heatSnapshots.push({
        roomId: room.id,
        temperature,
        simulatedTemp: temperature,
        status,
        timestamp,
      });
    }
  }

  await prisma.heatSnapshot.createMany({ data: heatSnapshots });

  console.log(`Seed complete!`);
  console.log(`  Users: 2 (admin@smarthome.uz / admin123, demo@smarthome.uz / demo123)`);
  console.log(`  Rooms: ${rooms.length}`);
  console.log(`  Devices: ${devices.length}`);
  console.log(`  Sensor data points: ${dataToCreate.length}`);
  console.log(`  Heat snapshots: ${heatSnapshots.length}`);
}

main()
  .catch((e) => {
    console.error(e);
    process.exit(1);
  })
  .finally(async () => {
    await prisma.$disconnect();
  });
