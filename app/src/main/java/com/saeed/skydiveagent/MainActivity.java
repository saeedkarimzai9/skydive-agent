package com.saeed.skydiveagent;
import android.app.Activity;
import android.os.Bundle;
import android.widget.*;
import android.view.Gravity;
public class MainActivity extends Activity {
    TextView chat;
    @Override protected void onCreate(Bundle b) {
        super.onCreate(b);
        LinearLayout root = new LinearLayout(this);
        root.setOrientation(LinearLayout.VERTICAL);
        root.setPadding(32,32,32,32);
        TextView title = new TextView(this);
        title.setText("Skydive Agent");
        title.setTextSize(30);
        title.setGravity(Gravity.CENTER);
        chat = new TextView(this);
        chat.setText("Salam Saeed. I am Skydive Agent.\nAsk me: coding, Roblox, PC parts, joke.\n");
        chat.setTextSize(18);
        EditText input = new EditText(this);
        input.setHint("Type here");
        Button send = new Button(this);
        send.setText("Send");
        send.setOnClickListener(v -> {
            String q = input.getText().toString().trim();
            if (q.isEmpty()) return;
            chat.append("\nYou: " + q + "\nAgent: " + answer(q.toLowerCase()) + "\n");
            input.setText("");
        });
        root.addView(title); root.addView(chat); root.addView(input); root.addView(send);
        setContentView(root);
    }
    String answer(String q) {
        if (q.contains("roblox")) return "Roblox Lua step 1: print(\"Hello Saeed\")";
        if (q.contains("code") || q.contains("coding")) return "Small project first. Tell me game, website, or app.";
        if (q.contains("pc") || q.contains("ram")) return "RAM is short memory. 32 GB is plenty.";
        if (q.contains("joke")) return "Why did the computer go to school? To get smarter bytes.";
        if (q.contains("salam") || q.contains("hello")) return "Wa alaikum assalam Saeed. What do we build?";
        return "I heard you. Ask coding, Roblox, PC parts, or joke.";
    }
}
