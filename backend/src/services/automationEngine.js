const prisma = require('../config/database');
const logger = require('../utils/logger');

class AutomationEngine {
  constructor(io) {
    this.io = io;
  }

  async checkSensorAutomations(deviceId, value) {
    try {
      const automations = await prisma.automation.findMany({
        where: {
          triggerDeviceId: deviceId,
          triggerType: 'SENSOR',
          isActive: true,
        },
        include: { actionDevice: true },
      });

      for (const automation of automations) {
        if (this.evaluateCondition(value, automation.condition, automation.triggerValue)) {
          await this.executeAction(automation);
        }
      }
    } catch (err) {
      logger.error('Automation check error:', err.message);
    }
  }

  async checkHeatAutomations(userId, roomHeatState) {
    try {
      const automations = await prisma.automation.findMany({
        where: {
          userId,
          triggerRoomId: roomHeatState.roomId,
          triggerType: 'HEAT_STATUS',
          isActive: true,
        },
        include: { actionDevice: true, triggerRoom: true },
      });

      for (const automation of automations) {
        if (!this.canRunAutomation(automation)) continue;
        if (this.evaluateHeatCondition(roomHeatState.status, automation.condition, automation.heatStatus)) {
          await this.executeAction(automation, {
            roomId: roomHeatState.roomId,
            status: roomHeatState.status,
            temperature: roomHeatState.simulatedTemp,
          });
        }
      }
    } catch (err) {
      logger.error('Heat automation check error:', err.message);
    }
  }

  canRunAutomation(automation) {
    if (!automation.lastTriggered) return true;
    return Date.now() - new Date(automation.lastTriggered).getTime() > 60 * 1000;
  }

  evaluateCondition(value, condition, threshold) {
    switch (condition) {
      case 'GT': return value > threshold;
      case 'LT': return value < threshold;
      case 'EQ': return value === threshold;
      case 'GTE': return value >= threshold;
      case 'LTE': return value <= threshold;
      default: return false;
    }
  }

  evaluateHeatCondition(currentStatus, condition, expectedStatus) {
    if (!expectedStatus) return false;
    const expected = expectedStatus.split(',').map((status) => status.trim());

    switch (condition) {
      case 'EQ': return currentStatus === expectedStatus;
      case 'IN': return expected.includes(currentStatus);
      case 'NEQ': return currentStatus !== expectedStatus;
      default: return expected.includes(currentStatus);
    }
  }

  async executeAction(automation, context = {}) {
    try {
      const data = { lastSeen: new Date() };
      if (automation.actionCommand === 'on') data.valueBool = true;
      else if (automation.actionCommand === 'off') data.valueBool = false;
      else if (automation.actionCommand === 'set') data.value = automation.actionValue;

      await prisma.device.update({
        where: { id: automation.actionDeviceId },
        data,
      });

      await prisma.automation.update({
        where: { id: automation.id },
        data: { lastTriggered: new Date() },
      });

      this.io.emit('device:status', {
        deviceId: automation.actionDeviceId,
        ...data,
        command: automation.actionCommand,
      });

      this.io.emit('automation:triggered', {
        automationId: automation.id,
        name: automation.name,
        action: automation.actionCommand,
        context,
      });

      logger.info(`Automation triggered: ${automation.name}`);
    } catch (err) {
      logger.error('Automation execution error:', err.message);
    }
  }
}

module.exports = AutomationEngine;
