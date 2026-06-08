export interface Pin {
  pin_id: string | null;
  title: string;
  description: string;
  category: string;
  lat: number;
  lng: number;
  user_id: string;
  created_at: string | null;
  expires_at: string | null;
}

export interface CreatePinRequest {
  title: string;
  description: string;
  category: string;
  lat: number;
  lng: number;
  user_id: string;
}
