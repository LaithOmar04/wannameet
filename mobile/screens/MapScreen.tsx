import React, { useState } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, Alert } from 'react-native';
import MapView, { Marker, PROVIDER_GOOGLE } from 'react-native-maps';
import { SafeAreaView } from 'react-native-safe-area-context';
import CreatePinModal from '../components/CreatePinModal';
// import { MapPinPlus } from 'lucide-react-native';
import { createPin } from '../services/pinService';
import { CreatePinRequest, Pin } from '../types/pin';

// TODO: Get current user location for initial region
const initialRegion = {
  latitude: 34.0689,
  longitude: -117.8235,
  latitudeDelta: 0.02,
  longitudeDelta: 0.02,
};

const MapScreen: React.FC = () => {
  const [isCreatePinModalVisible, setIsCreatePinModalVisible] = useState(false);
  // TODO: Use current GPS location to initialize the map region.
  const [mapCenter, setMapCenter] = useState({
    latitude: initialRegion.latitude,
    longitude: initialRegion.longitude,
  });
  const [pins, setPins] = useState<Pin[]>([]);
  const [isCreatingPin, setIsCreatingPin] = useState(false);
  const [createPinError, setCreatePinError] = useState<string | null>(null);

  const handleCreatePin = async (data: CreatePinRequest) => {
    setIsCreatingPin(true);
    setCreatePinError(null);
    try {
      const createdPin = await createPin(data);
      setPins(prevPins => [...prevPins, createdPin]);
      setIsCreatePinModalVisible(false);
    } catch (error: any) {
      const errorMessage = error.message || 'An unexpected error occurred.';
      setCreatePinError(errorMessage);
      console.error('Failed to create pin:', error);

      Alert.alert('Error', `Failed to create pin: ${errorMessage}`);
    } finally {
      setIsCreatingPin(false);
    }
  };


  // TODO: Load nearby pins from backend
  // TODO: Add a button to refresh pins

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Wannameet</Text>
      </View>
      <MapView
        style={styles.map}
        provider={PROVIDER_GOOGLE}
        initialRegion={initialRegion}
        // TODO: Pin placement currently uses map center coordinates.
        onRegionChangeComplete={(region) => setMapCenter({ latitude: region.latitude, longitude: region.longitude })}
      >
        {pins.map((pin, index) => (
          <Marker
            key={pin.pin_id || index}
            coordinate={{ latitude: pin.lat, longitude: pin.lng }}
            title={pin.title}
            description={pin.description}
          />
        ))}
      </MapView>

      <TouchableOpacity
        style={styles.addPinButton}
        onPress={() => setIsCreatePinModalVisible(true)}
      >
        {/* TODO: add svg support */}
        <Text style={{color: 'white', fontSize: 28, lineHeight: 30}}>+</Text>
      </TouchableOpacity>

      {/* TODO: Pass isCreatingPin and createPinError to CreatePinModal if it's updated to accept them. */}
      <CreatePinModal
        visible={isCreatePinModalVisible}
        onClose={() => setIsCreatePinModalVisible(false)}
        onSubmit={handleCreatePin}
        defaultLat={mapCenter.latitude}
        defaultLng={mapCenter.longitude}
        userId="test_user"
      />
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  header: {
    padding: 15,
    backgroundColor: '#fff',
    alignItems: 'center',
    borderBottomWidth: 1,
    borderBottomColor: '#eee',
  },
  title: {
    fontSize: 20,
    fontWeight: 'bold',
  },
  map: {
    flex: 1,
    width: '100%',
  },
  addPinButton: {
    position: 'absolute',
    bottom: 30,
    right: 30,
    backgroundColor: '#007AFF', // A nice blue color
    borderRadius: 30,
    width: 60,
    height: 60,
    justifyContent: 'center',
    alignItems: 'center',
    shadowColor: '#000',
    shadowOffset: {
      width: 0,
      height: 2,
    },
    shadowOpacity: 0.25,
    shadowRadius: 3.84,
    elevation: 5,
  },
});

export default MapScreen;
