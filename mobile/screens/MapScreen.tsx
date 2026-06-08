import React, { useState } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, Alert } from 'react-native';
import MapView, { Marker, PROVIDER_GOOGLE } from 'react-native-maps';
import { SafeAreaView } from 'react-native-safe-area-context';
// import { MapPinPlus } from 'lucide-react-native';
import CreatePinModal from '../components/CreatePinModal';
import { CreatePinRequest } from '../types/pin';

// TODO: Get current user location for initial region
const initialRegion = {
  latitude: 34.0689,
  longitude: -117.8235,
  latitudeDelta: 0.02,
  longitudeDelta: 0.02,
};

const MapScreen: React.FC = () => {
  const [isCreatePinModalVisible, setIsCreatePinModalVisible] = useState(false);

  const handleCreatePin = (pinData: CreatePinRequest) => {
    console.log('New Pin Submitted:', pinData);
    Alert.alert('Pin Created', `Title: ${pinData.title}\nCategory: ${pinData.category}\nLat: ${pinData.lat}, Lng: ${pinData.lng}`);
    setIsCreatePinModalVisible(false);
  };

  // TODO: Load nearby pins from backend
  // TODO: Add a button to refresh pins
  // TODO: Add a button to create a new pin

  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.header}>
        <Text style={styles.title}>Wannameet</Text>
      </View>
      <MapView
        style={styles.map}
        provider={PROVIDER_GOOGLE}
        initialRegion={initialRegion}
      >
        {/* // TODO: Handle opening pin details on marker press */}
        <Marker
          coordinate={{
            latitude: initialRegion.latitude,
            longitude: initialRegion.longitude,
          }}
          title="Test Pin"
        />
      </MapView>

      <TouchableOpacity
        style={styles.addPinButton}
        onPress={() => setIsCreatePinModalVisible(true)}
      >
        {/* TODO: add svg support */}
        {/* <MapPinPlus size={28} color="white" /> */}
        <Text style="">+</Text>
      </TouchableOpacity>

      <CreatePinModal
        visible={isCreatePinModalVisible}
        onClose={() => setIsCreatePinModalVisible(false)}
        onSubmit={handleCreatePin}
        defaultLat={initialRegion.latitude}
        defaultLng={initialRegion.longitude}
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
