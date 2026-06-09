import React, { useState, useEffect } from 'react';
import { StyleSheet, Text, View, TouchableOpacity, Alert } from 'react-native';
import MapView, { Marker, PROVIDER_GOOGLE } from 'react-native-maps';
import { SafeAreaView, useSafeAreaInsets } from 'react-native-safe-area-context';
import CreatePinModal from '../components/CreatePinModal';
// import { MapPinPlus } from 'lucide-react-native';
import { createPin, getNearbyPins } from '../services/pinService';
import { CreatePinRequest, Pin } from '../types/pin';

// TODO: Get current user location for initial region
const initialRegion = {
  latitude: 33.97376634448059,
  longitude: -117.32804768669352,
  latitudeDelta: 0.02,
  longitudeDelta: 0.02,
};

const DEFAULT_SEARCH_RADIUS = 2.0;

const MapScreen: React.FC = () => {
  const insets = useSafeAreaInsets();

  const dynamicStyles = {
    refreshPinsButton: {
      bottom: insets.bottom + 100,
      right: insets.right + 30,
    },
    addPinButton: {
      bottom: insets.bottom + 30,
      right: insets.right + 30,
    },
    pinPopup: {
      bottom: insets.bottom + 160,
    },
  };

  const [selectedPin, setSelectedPin] = useState<Pin | null>(null);

  const formatTimeAgo = (createdAt: string | null | undefined): string => {
    if (!createdAt) {
      return "Created time unknown";
    }
    const createdDate = new Date(createdAt);
    if (isNaN(createdDate.getTime())) {
      return "Created time unknown";
    }
  
    const now = new Date();
    const diffInSeconds = (now.getTime() - createdDate.getTime()) / 1000;
    const diffInMinutes = diffInSeconds / 60;
    const diffInHours = diffInMinutes / 60;
  
    if (diffInMinutes < 1) {
      return "Created just now";
    } else if (diffInMinutes < 60) {
      return `Created ${Math.floor(diffInMinutes)} min ago`;
    } else if (diffInHours < 2) {
      return "Created 1 hr ago";
    } else {
      return `Created ${Math.floor(diffInHours)} hrs ago`;
    }
  };

  const [isCreatePinModalVisible, setIsCreatePinModalVisible] = useState(false);
  // TODO: Use current GPS location to initialize the map region.
  const [mapCenter, setMapCenter] = useState({
    latitude: initialRegion.latitude,
    longitude: initialRegion.longitude,
  });
  const [pins, setPins] = useState<Pin[]>([]);
  const [isCreatingPin, setIsCreatingPin] = useState(false);
  const [createPinError, setCreatePinError] = useState<string | null>(null);

  const [isLoadingPins, setIsLoadingPins] = useState(false);
  const [loadPinsError, setLoadPinsError] = useState<string | null>(null);

  const loadNearbyPins = async (lat: number, lng: number) => {
    setIsLoadingPins(true);
    setLoadPinsError(null);
    try {
      const nearbyPins = await getNearbyPins(
        lat,
        lng,
        DEFAULT_SEARCH_RADIUS
      );
      setPins(nearbyPins);
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'An unknown error occurred.';
      setLoadPinsError(errorMessage);
      console.error("Failed to load nearby pins:", error);
    } finally {
      setIsLoadingPins(false);
    }
  };

  useEffect(() => {
    loadNearbyPins(initialRegion.latitude, initialRegion.longitude);
  }, []);

  const handleCreatePin = async (data: CreatePinRequest) => {
    setIsCreatingPin(true);
    setCreatePinError(null);
    try {
      const createdPin = await createPin(data);
      setPins(prevPins => [...prevPins, createdPin]);
      setIsCreatePinModalVisible(false);
    } catch (error) {
      const errorMessage = error instanceof Error ? error.message : 'An unexpected error occurred.';
      setCreatePinError(errorMessage);
      console.error('Failed to create pin:', error);

      Alert.alert('Error', `Failed to create pin: ${errorMessage}`);
    } finally {
      setIsCreatingPin(false);
    }
  };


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
        showsMyLocationButton={false}
        toolbarEnabled={false}
        // TODO: Pin placement currently uses map center coordinates.
        onRegionChangeComplete={(region) => 
          setMapCenter({ 
            latitude: region.latitude, 
            longitude: region.longitude 
          })
        }
      >
        {pins.map((pin, index) => (
          <Marker
            key={pin.pin_id || index}
            coordinate={{ latitude: pin.lat, longitude: pin.lng }}
            onPress={() => setSelectedPin(pin)}
          />
        ))}
      </MapView>

      {selectedPin && (
        <View style={[styles.pinPopup, dynamicStyles.pinPopup]}>
          <TouchableOpacity style={styles.pinPopupCloseButton} onPress={() => setSelectedPin(null)}>
            <Text style={styles.pinPopupCloseText}>X</Text>
          </TouchableOpacity>
          <Text style={styles.pinPopupTitle}>{selectedPin.title}</Text>
          <Text style={styles.pinPopupDescription}>{selectedPin.description}</Text>
          <Text style={styles.pinPopupCategory}>Category: {selectedPin.category}</Text>
          <Text style={styles.pinPopupTimeAgo}>{formatTimeAgo(selectedPin.created_at)}</Text>
        </View>
      )}
      
      {isLoadingPins && (
        <View style={styles.overlay}>
          <Text>Loading pins...</Text>
        </View>
      )}

      {loadPinsError && (
        <View style={[styles.overlay, styles.errorOverlay]}>
          <Text style={styles.errorText}>Error: {loadPinsError}</Text>
        </View>
      )}

      <TouchableOpacity
        style={[styles.refreshPinsButton, dynamicStyles.refreshPinsButton]}
        onPress={() => loadNearbyPins(mapCenter.latitude, mapCenter.longitude)}
        disabled={isLoadingPins}
      >
        <Text style={{color: 'white', fontSize: 28, lineHeight: 30}}>{isLoadingPins ? "..." : "↻"}</Text>
      </TouchableOpacity>

      <TouchableOpacity
        style={[styles.addPinButton, dynamicStyles.addPinButton]}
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
  refreshPinsButton: {
    position: 'absolute',
    backgroundColor: '#007AFF',
    borderRadius: 25,
    width: 50,
    height: 50,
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
  addPinButton: {
    position: 'absolute',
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
  overlay: {
    position: 'absolute',
    top: 110,
    alignSelf: 'center',
    backgroundColor: 'rgba(255, 255, 255, 0.9)',
    padding: 10,
    borderRadius: 8,
    alignItems: 'center',
    justifyContent: 'center',
    shadowColor: '#000',
    shadowOffset: {
      width: 0,
      height: 1,
    },
    shadowOpacity: 0.22,
    shadowRadius: 2.22,
    elevation: 3,
  },
  errorOverlay: {
    backgroundColor: 'rgba(255, 220, 220, 0.95)',
  },
  errorText: {
    color: '#D8000C',
  },
  pinPopup: {
    position: "absolute",
    left: 20,
    right: 20,
    backgroundColor: "#fff",
    borderRadius: 12,
    padding: 16,
    elevation: 6,
    shadowColor: "#000",
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.25,
    shadowRadius: 4,
  },
  pinPopupTitle: {
    fontSize: 18,
    fontWeight: 'bold',
    marginBottom: 5,
  },
  pinPopupDescription: {
    fontSize: 14,
    marginBottom: 10,
  },
  pinPopupCategory: {
    fontSize: 12,
    fontStyle: 'italic',
    color: '#666',
    marginBottom: 10,
  },
  pinPopupTimeAgo:{
    fontSize: 12,
    color: '#666',
  },
  pinPopupCloseButton: {
    position: 'absolute',
    top: 8,
    right: 8,
    backgroundColor: '#f0f0f0',
    borderRadius: 15,
    width: 40,
    height: 30,
    justifyContent: 'center',
    alignItems: 'center',
  },
  pinPopupCloseText: {
    fontSize: 18,
    color: '#333',
    lineHeight: 30,
  },
});

export default MapScreen;
