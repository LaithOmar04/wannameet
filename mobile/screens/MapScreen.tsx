import React from 'react';
import { View, Text, StyleSheet, SafeAreaView } from 'react-native';

const MapScreen: React.FC = () => {
  return (
    <SafeAreaView style={styles.container}>
      <View style={styles.content}>
        <Text style={styles.title}>Wannameet</Text>
        <Text style={styles.placeholderText}>Map screen coming soon.</Text>
        {/* TODO: Add components for: */}
        {/* - Current location display */}
        {/* - Map rendering (e.g., using react-native-maps) */}
        {/* - Nearby pin loading/display */}
        {/* - Refresh button */}
        {/* - Create-pin button */}
        {/* - Pin details view (on pin tap) */}
      </View>
    </SafeAreaView>
  );
};

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
  },
  content: {
    flex: 1,
    alignItems: 'center',
    justifyContent: 'center',
    padding: 20,
  },
  title: {
    fontSize: 24,
    fontWeight: 'bold',
    marginBottom: 10,
  },
  placeholderText: {
    fontSize: 16,
    color: '#888',
  },
});

export default MapScreen;
