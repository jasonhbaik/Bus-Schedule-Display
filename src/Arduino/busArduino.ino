#include <LiquidCrystal.h>


// initialize the library by associating any needed LCD interface pin
// with the arduino pin number it is connected to
const int rs = 12, en = 11, d4 = 5, d5 = 4, d6 = 3, d7 = 2;
String input;

LiquidCrystal lcd(rs, en, d4, d5, d6, d7);

int findSeparator(String s, int &gountill1, int &gountill2)
{

    int index = s.indexOf("|");
    for(gountill1 = 0; gountill1 <= index; gountill1++);
    for(gountill2 = index; gountill2 <= s.length(); gountill2++);

    return index;
    
}

void setup() {
  // set up the LCD's number of columns and rows:
  lcd.begin(16, 2);
  lcd.print("FIRST BUS: ");  
  lcd.setCursor(0,1);
  lcd.print("NEXT BUS: ");
  Serial.begin(9600);
  Serial.setTimeout(1);
  }

void loop() {
  // set the cursor to column 0, line 1
  // (note: line 1 is the second row, since counting begins with 0):
  //lcd.setCursor(0, 1);
  // print the number of seconds since reset:
  //lcd.print(millis() / 1000);

  if(Serial.available() > 0)
  {
    input = "";
    input = Serial.readStringUntil('\n');

    int i1 = 0, i2 = 0;

    int middle = findSeparator(input,i1, i2);

    String bus1 = input.substring(0,middle);
    String bus2 = input.substring(middle+1, i2);

    lcd.setCursor(13,0); //first bus
    lcd.print(bus1);
    lcd.setCursor(13,1); //second bus
    lcd.print(bus2);
    lcd.setCursor(15,0);
    lcd.print('m');
    lcd.setCursor(15,1);
    lcd.print('m');
    
    delay(10);
  }


}
