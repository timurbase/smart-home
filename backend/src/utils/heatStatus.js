const HEAT_STATUS = {
  COLD: 'COLD',
  NORMAL: 'NORMAL',
  HOT: 'HOT',
  VERY_HOT: 'VERY_HOT',
};

function getHeatStatus(temperature, room) {
  if (temperature < room.comfortMin) return HEAT_STATUS.COLD;
  if (temperature <= room.comfortMax) return HEAT_STATUS.NORMAL;
  if (temperature <= room.criticalMax) return HEAT_STATUS.HOT;
  return HEAT_STATUS.VERY_HOT;
}

function getHeatStatusLabel(status) {
  const labels = {
    [HEAT_STATUS.COLD]: 'Sovuq',
    [HEAT_STATUS.NORMAL]: 'Normal',
    [HEAT_STATUS.HOT]: 'Issiq',
    [HEAT_STATUS.VERY_HOT]: 'Juda issiq',
  };
  return labels[status] || status;
}

function roundTemperature(value) {
  return Math.round((value + Number.EPSILON) * 10) / 10;
}

module.exports = {
  HEAT_STATUS,
  getHeatStatus,
  getHeatStatusLabel,
  roundTemperature,
};
