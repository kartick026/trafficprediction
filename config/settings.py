"""
Configuration management for Traffic Prediction and Management System
"""

import json
import os
from pathlib import Path
from typing import Dict, Any, Optional
import logging

logger = logging.getLogger(__name__)


class Config:
    """
    Configuration manager for the traffic management system
    """
    
    def __init__(self, config_path: str = "config/config.json"):
        """
        Initialize configuration
        
        Args:
            config_path: Path to configuration file
        """
        self.config_path = config_path
        self.config = self._load_config()
        
        # Create necessary directories
        self._create_directories()
    
    def _load_config(self) -> Dict[str, Any]:
        """
        Load configuration from JSON file
        
        Returns:
            Configuration dictionary
        """
        try:
            with open(self.config_path, 'r') as f:
                config = json.load(f)
            logger.info(f"Configuration loaded from {self.config_path}")
            return config
        except FileNotFoundError:
            logger.error(f"Configuration file not found: {self.config_path}")
            raise
        except json.JSONDecodeError as e:
            logger.error(f"Error parsing configuration file: {e}")
            raise
    
    def _create_directories(self):
        """
        Create necessary directories if they don't exist
        """
        directories = [
            self.system['output_dir'],
            self.system['models_dir'],
            self.system['data_dir'],
            'logs',
            'output/visualizations',
            'output/detections',
            'output/predictions'
        ]
        
        for directory in directories:
            os.makedirs(directory, exist_ok=True)
            logger.debug(f"Created directory: {directory}")
    
    @property
    def system(self) -> Dict[str, Any]:
        """Get system configuration"""
        return self.config.get('system', {})
    
    @property
    def lstm_config(self) -> Dict[str, Any]:
        """Get LSTM configuration"""
        return self.config.get('lstm_config', {})
    
    @property
    def yolo_config(self) -> Dict[str, Any]:
        """Get YOLO configuration"""
        return self.config.get('yolo_config', {})
    
    @property
    def ppo_config(self) -> Dict[str, Any]:
        """Get PPO configuration"""
        return self.config.get('ppo_config', {})
    
    @property
    def data_paths(self) -> Dict[str, str]:
        """Get data paths configuration"""
        return self.config.get('data_paths', {})
    
    @property
    def simulation(self) -> Dict[str, Any]:
        """Get simulation configuration"""
        return self.config.get('simulation', {})
    
    def get(self, key: str, default: Any = None) -> Any:
        """
        Get configuration value by key
        
        Args:
            key: Configuration key (supports dot notation)
            default: Default value if key not found
            
        Returns:
            Configuration value
        """
        keys = key.split('.')
        value = self.config
        
        for k in keys:
            if isinstance(value, dict) and k in value:
                value = value[k]
            else:
                return default
        
        return value
    
    def set(self, key: str, value: Any):
        """
        Set configuration value by key
        
        Args:
            key: Configuration key (supports dot notation)
            value: Value to set
        """
        keys = key.split('.')
        config = self.config
        
        for k in keys[:-1]:
            if k not in config:
                config[k] = {}
            config = config[k]
        
        config[keys[-1]] = value
        logger.info(f"Configuration updated: {key} = {value}")
    
    def save(self, path: Optional[str] = None):
        """
        Save configuration to file
        
        Args:
            path: Path to save configuration (default: original path)
        """
        save_path = path or self.config_path
        
        try:
            with open(save_path, 'w') as f:
                json.dump(self.config, f, indent=2)
            logger.info(f"Configuration saved to {save_path}")
        except Exception as e:
            logger.error(f"Error saving configuration: {e}")
            raise
    
    def validate(self) -> bool:
        """
        Validate configuration
        
        Returns:
            True if configuration is valid
        """
        required_keys = [
            'system.name',
            'system.version',
            'lstm_config.enabled',
            'yolo_config.enabled',
            'ppo_config.enabled'
        ]
        
        for key in required_keys:
            if self.get(key) is None:
                logger.error(f"Missing required configuration: {key}")
                return False
        
        # Validate data paths
        data_paths = self.data_paths
        for path_name, path_value in data_paths.items():
            if not os.path.exists(path_value) and 'YOUR_' not in path_value:
                logger.warning(f"Data path does not exist: {path_name} = {path_value}")
        
        logger.info("Configuration validation completed")
        return True
    
    def update_from_args(self, args: Dict[str, Any]):
        """
        Update configuration from command line arguments
        
        Args:
            args: Dictionary of command line arguments
        """
        for key, value in args.items():
            if value is not None:
                self.set(key, value)
                logger.info(f"Configuration updated from args: {key} = {value}")
    
    def get_model_path(self, component: str) -> str:
        """
        Get model path for a component
        
        Args:
            component: Component name ('lstm', 'yolo', 'ppo')
            
        Returns:
            Model path
        """
        if component == 'lstm':
            return self.lstm_config.get('model_path', 'models/lstm_traffic_model.h5')
        elif component == 'yolo':
            return self.yolo_config.get('model_path', 'models/yolo_vehicle_model.pt')
        elif component == 'ppo':
            return self.ppo_config.get('model_path', 'models/ppo_traffic_controller.zip')
        else:
            raise ValueError(f"Unknown component: {component}")
    
    def get_data_path(self, data_type: str) -> str:
        """
        Get data path for a data type
        
        Args:
            data_type: Data type ('pems_data', 'pems_adj', 'bdd100k_images', etc.)
            
        Returns:
            Data path
        """
        return self.data_paths.get(data_type, f"data/{data_type}")
    
    def is_component_enabled(self, component: str) -> bool:
        """
        Check if a component is enabled
        
        Args:
            component: Component name ('lstm', 'yolo', 'ppo')
            
        Returns:
            True if component is enabled
        """
        if component == 'lstm':
            return self.lstm_config.get('enabled', False)
        elif component == 'yolo':
            return self.yolo_config.get('enabled', False)
        elif component == 'ppo':
            return self.ppo_config.get('enabled', False)
        else:
            return False
    
    def get_training_config(self, component: str) -> Dict[str, Any]:
        """
        Get training configuration for a component
        
        Args:
            component: Component name ('lstm', 'yolo', 'ppo')
            
        Returns:
            Training configuration dictionary
        """
        if component == 'lstm':
            return {
                'epochs': self.lstm_config.get('epochs', 100),
                'batch_size': self.lstm_config.get('batch_size', 32),
                'learning_rate': self.lstm_config.get('learning_rate', 0.001),
                'validation_split': self.lstm_config.get('validation_split', 0.2)
            }
        elif component == 'yolo':
            return {
                'epochs': self.yolo_config.get('epochs', 100),
                'batch_size': self.yolo_config.get('batch_size', 16),
                'img_size': self.yolo_config.get('img_size', 640)
            }
        elif component == 'ppo':
            return {
                'total_timesteps': self.ppo_config.get('total_timesteps', 100000),
                'learning_rate': self.ppo_config.get('learning_rate', 3e-4),
                'n_steps': self.ppo_config.get('n_steps', 2048),
                'batch_size': self.ppo_config.get('batch_size', 64)
            }
        else:
            raise ValueError(f"Unknown component: {component}")
    
    def get_inference_config(self, component: str) -> Dict[str, Any]:
        """
        Get inference configuration for a component
        
        Args:
            component: Component name ('lstm', 'yolo', 'ppo')
            
        Returns:
            Inference configuration dictionary
        """
        if component == 'lstm':
            return {
                'sequence_length': self.lstm_config.get('sequence_length', 12),
                'prediction_horizon': self.lstm_config.get('prediction_horizon', 3)
            }
        elif component == 'yolo':
            return {
                'confidence_threshold': self.yolo_config.get('confidence_threshold', 0.5),
                'iou_threshold': self.yolo_config.get('iou_threshold', 0.45),
                'device': self.yolo_config.get('device', 'auto')
            }
        elif component == 'ppo':
            return {
                'simulation_time': self.simulation.get('simulation_time', 3600),
                'step_size': self.simulation.get('step_size', 1.0)
            }
        else:
            raise ValueError(f"Unknown component: {component}")


def create_default_config(config_path: str = "config/config.json"):
    """
    Create default configuration file
    
    Args:
        config_path: Path to save configuration file
    """
    default_config = {
        "system": {
            "name": "Traffic Prediction and Management System",
            "version": "1.0.0",
            "log_level": "INFO",
            "output_dir": "output",
            "models_dir": "models",
            "data_dir": "data"
        },
        "lstm_config": {
            "enabled": True,
            "model_path": "models/lstm_traffic_model.h5",
            "sequence_length": 12,
            "prediction_horizon": 3,
            "hidden_units": 64,
            "dropout_rate": 0.2,
            "learning_rate": 0.001,
            "batch_size": 32,
            "epochs": 100,
            "validation_split": 0.2
        },
        "yolo_config": {
            "enabled": True,
            "model_path": "models/yolo_vehicle_model.pt",
            "confidence_threshold": 0.5,
            "iou_threshold": 0.45,
            "device": "auto",
            "img_size": 640,
            "batch_size": 16,
            "epochs": 100
        },
        "ppo_config": {
            "enabled": True,
            "model_path": "models/ppo_traffic_controller.zip",
            "net_file": "YOUR_NET_FILE.net.xml",
            "route_file": "YOUR_ROUTE_FILE.rou.xml",
            "config_file": "sumo_config.sumocfg",
            "learning_rate": 3e-4,
            "n_steps": 2048,
            "batch_size": 64,
            "n_epochs": 10,
            "gamma": 0.99,
            "gae_lambda": 0.95,
            "clip_range": 0.2,
            "ent_coef": 0.0,
            "vf_coef": 0.5,
            "total_timesteps": 100000,
            "eval_freq": 10000
        },
        "data_paths": {
            "pems_data": "data/pems/PEMSBAY_2022.npy",
            "pems_adj": "data/pems/adj_mx_bay.pkl",
            "bdd100k_images": "data/bdd100k/images",
            "bdd100k_labels": "data/bdd100k/labels",
            "bdd100k_yaml": "config/bdd100k.yaml"
        },
        "simulation": {
            "simulation_time": 3600,
            "step_size": 1.0,
            "yellow_time": 3,
            "min_green_time": 10,
            "max_green_time": 60
        }
    }
    
    os.makedirs(os.path.dirname(config_path), exist_ok=True)
    
    with open(config_path, 'w') as f:
        json.dump(default_config, f, indent=2)
    
    logger.info(f"Default configuration created at {config_path}")


if __name__ == "__main__":
    # Create default configuration
    create_default_config()
    print("Default configuration created successfully!")
