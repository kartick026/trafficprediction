import pickle
import numpy as np

def load_pems_data(npy_path: str, pkl_path: str):
    """
    Safely loads the PEMS-BAY dataset components.

    Args:
        npy_path (str): Path to the .npy file containing traffic data.
        pkl_path (str): Path to the .pkl file containing the adjacency matrix.

    Returns:
        tuple: A tuple containing the adjacency matrix and the traffic data,
               or (None, None) if loading fails.
    """
    try:
        with open(pkl_path, 'rb') as f:
            # The pickle file contains: sensor_ids, sensor_id_to_ind, adj_mx
            pickle_data = pickle.load(f)
            adj_mx = pickle_data[2]
        
        traffic_data = np.load(npy_path)
        print("PEMS data loaded successfully.")
        print(f"Adjacency matrix shape: {adj_mx.shape}")
        print(f"Traffic data shape: {traffic_data.shape}")
        
        return adj_mx, traffic_data

    except FileNotFoundError as e:
        print(f"Error loading PEMS data: {e}")
        print("Please ensure the paths in your training script are correct.")
        return None, None
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        return None, None