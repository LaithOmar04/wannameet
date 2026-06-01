import React from 'react';
import { StyleSheet, Text, View } from 'react-native';
import MapView, { Marker, PROVIDER_DEFAULT } from 'react-native-maps';
import { SafeAreaView } from 'react-native-safe-area-context';

// TODO: Get current user location for initial region
const initialRegion = {
  latitude: 34.0689,
  longitude: -117.8235,
  latitudeDelta: 0.02,
  longitudeDelta: 0.02,
};

const MapScreen: React.FC = () => {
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
        provider={PROVIDER_DEFAULT}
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
});

export default MapScreen;
