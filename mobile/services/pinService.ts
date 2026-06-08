import { Pin, CreatePinRequest } from "../types/pin";
import Constants from "expo-constants";

const API_BASE_URL = Constants.expoConfig?.extra?.apiUrl;
console.log("RUNTIME API URL:", API_BASE_URL);

if (!API_BASE_URL) {
  throw new Error("API URL is not configured");
}

export async function createPin(data: CreatePinRequest): Promise<Pin> {
  const response = await fetch(`${API_BASE_URL}/pins`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(data),
  });

  if (!response.ok) {
    const errorBody = await response.json().catch(() => null);
    throw new Error(errorBody?.detail || "Failed to create pin");
  }

  return response.json();
}

export async function getNearbyPins(
  lat: number,
  lng: number,
  radius: number
): Promise<Pin[]> {
  const params = new URLSearchParams({
    lat: String(lat),
    lng: String(lng),
    radius: String(radius),
  });

  const response = await fetch(`${API_BASE_URL}/pins/nearby?${params}`);

  if (!response.ok) {
    const errorBody = await response.json().catch(() => null);
    throw new Error(errorBody?.detail || "Failed to load nearby pins");
  }

  const data = await response.json();
  return data.pins;
}