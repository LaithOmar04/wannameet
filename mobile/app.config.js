import path from 'path';
import dotenv from 'dotenv';

dotenv.config({
  path: path.resolve(__dirname, '../.env'),
  override: true, // Ensure root .env values override any stale Expo/shell env vars
});

console.log("CONFIG API URL:", process.env.EXPO_PUBLIC_API_URL);

if (!process.env.GOOGLE_MAPS_ANDROID_API_KEY) {
  throw new Error('GOOGLE_MAPS_ANDROID_API_KEY is not set');
}
if (!process.env.EXPO_PUBLIC_API_URL) {
  throw new Error('EXPO_PUBLIC_API_URL is not set');
}

export default {
  expo: {
    name: 'mobile',
    slug: 'mobile',
    version: '1.0.0',
    orientation: 'portrait',
    icon: './assets/icon.png',
    userInterfaceStyle: 'light',

    ios: {
      supportsTablet: true,
    },

    android: {
      adaptiveIcon: {
        backgroundColor: '#E6F4FE',
        foregroundImage: './assets/android-icon-foreground.png',
        backgroundImage: './assets/android-icon-background.png',
        monochromeImage: './assets/android-icon-monochrome.png',
      },
      predictiveBackGestureEnabled: false,
      package: 'com.laith8888sorganization.mobile',
      config: {
        googleMaps: {
          apiKey: process.env.GOOGLE_MAPS_ANDROID_API_KEY,
        },
      },
      usesCleartextTraffic: true,
    },

    web: {
      favicon: './assets/favicon.png',
    },

    extra: {
      apiUrl: process.env.EXPO_PUBLIC_API_URL,
      eas: {
        projectId: '9233db65-1426-4bae-8e3b-7c97b14dca06',
      },
    },

    owner: 'laith8888s-organization',
  },
};