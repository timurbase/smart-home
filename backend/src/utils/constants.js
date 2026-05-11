const DEVICE_CATEGORIES = {
  TEMPERATURE: { unit: '°C', min: -40, max: 80 },
  HUMIDITY: { unit: '%', min: 0, max: 100 },
  LIGHT: { unit: 'lux', min: 0, max: 65535 },
  MOTION: { unit: '', min: 0, max: 1 },
  RELAY: { unit: '', min: 0, max: 1 },
  THERMOSTAT: { unit: '°C', min: 10, max: 35 },
};

const PAGINATION = {
  DEFAULT_PAGE: 1,
  DEFAULT_LIMIT: 20,
  MAX_LIMIT: 100,
};

module.exports = { DEVICE_CATEGORIES, PAGINATION };
