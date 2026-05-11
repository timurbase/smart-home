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

  async executeAction(automation) {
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
      });

      logger.info(`Automation triggered: ${automation.name}`);
    } catch (err) {
      logger.error('Automation execution error:', err.message);
    }
  }
}

module.exports = AutomationEngine;
