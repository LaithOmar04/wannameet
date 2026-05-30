import MapScreen from './screens/MapScreen';
import { StyleSheet } from 'react-native';

export default function App() {
  return (
    <MapScreen />
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: '#fff',
    alignItems: 'center',
    justifyContent: 'center',
  },
});
