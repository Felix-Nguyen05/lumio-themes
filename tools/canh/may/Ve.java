package vn.lumio.panel.core.packs;

import java.awt.*;
import java.awt.font.TextAttribute;
import java.awt.geom.*;
import java.awt.image.*;
import java.io.*;
import java.nio.file.Files;
import java.util.*;
import javax.imageio.ImageIO;

/**
 * Vẽ màn chờ hoặc đoạn giới thiệu ra khung hình trên máy tính, bằng chính lớp Scene của app.
 * Ve <gói> <png của gói> <chữ tên theme | -> <từ ms> <tới ms> <bước ms> <ra: tệp.png hoặc - (rgb24 thô)>
 * Đồng hồ chỉ để xem thử, đặt như SceneSaver; hình chuẩn là ảnh chụp trong máy ảo.
 */
public final class Ve implements Scene.Pen {
    static final float DP = 1.5625f;
    final Map<String, BufferedImage> pictures = new HashMap<>();
    Graphics2D g;
    String title = "";
    static Font thin, light, regular;
    static BufferedImage sky;

    static Color color(int argb) { return new Color(argb, true); }

    public void picture(String file, float x, float y, float px, float py, float sx, float sy, float deg, float alpha) {
        if (alpha <= 0) return;
        AffineTransform t = AffineTransform.getTranslateInstance(x, y);
        t.rotate(Math.toRadians(deg));
        t.scale(sx, sy);
        t.translate(-px, -py);
        Composite was = g.getComposite();
        g.setComposite(AlphaComposite.SrcOver.derive(Math.min(1, alpha)));
        g.drawImage(pictures.get(file), t, null);
        g.setComposite(was);
    }
    public void disc(float x, float y, float r, int argb) { g.setColor(color(argb)); g.fill(new Ellipse2D.Float(x - r, y - r, 2 * r, 2 * r)); }
    public void glow(float x, float y, float r, int argb) {
        float[] at = new float[9];
        Color[] c = new Color[9];
        for (int i = 0; i < 9; i++) {
            float f = at[i] = i / 8f, s = (1 - f) * (1 - f) * (1 + 2 * f);
            c[i] = color(Math.round((argb >>> 24) * s) << 24 | argb & 0xFFFFFF);
        }
        g.setPaint(new RadialGradientPaint(x, y, r, at, c));
        g.fill(new Ellipse2D.Float(x - r, y - r, 2 * r, 2 * r));
    }
    public void line(float x1, float y1, float x2, float y2, float wide, int argb) {
        g.setColor(color(argb));
        g.setStroke(new BasicStroke(wide, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND));
        g.draw(new Line2D.Float(x1, y1, x2, y2));
    }
    public void arc(float x, float y, float r, float sweep, float wide, int argb) {
        g.setColor(color(argb));
        g.setStroke(new BasicStroke(wide, BasicStroke.CAP_ROUND, BasicStroke.JOIN_ROUND));
        g.draw(new Arc2D.Float(x - r, y - r, 2 * r, 2 * r, 90, -sweep, Arc2D.OPEN));
    }
    public void iris(float x, float y, float r, int argb) {
        if (r < 1) g.setColor(color(argb));
        else g.setPaint(new RadialGradientPaint(x, y, r, new float[]{0, .7f, 1}, new Color[]{color(argb & 0xFFFFFF), color(argb & 0xFFFFFF), color(argb)}));
        g.fillRect(0, 0, Scene.WIDE, Scene.HIGH);
    }
    float write(Font font, String s, float x, float y, String align, int argb) {
        FontMetrics m = g.getFontMetrics(font);
        float w = m.stringWidth(s);
        g.setFont(font);
        g.setColor(color(argb));
        g.drawString(s, "left".equals(align) ? x : "right".equals(align) ? x - w : x - w / 2, y);
        return w;
    }
    static Font font(Font f, float px, float tight) {
        Map<TextAttribute, Object> a = new HashMap<>();
        a.put(TextAttribute.SIZE, px);
        a.put(TextAttribute.TRACKING, tight);
        return f.deriveFont(a);
    }
    public void name(Scene.Words at, float alpha, float rise) {
        if (alpha <= 0 || title.isEmpty()) return;
        Font f = font(light, 100, -.01f);
        float w = g.getFontMetrics(f).stringWidth(title);
        if (w > at.wide) f = font(light, 100 * at.wide / w, -.01f);
        write(f, title, at.x, at.y + rise, at.align, Math.round(255 * alpha) << 24 | at.ink & 0xFFFFFF);
        float half = "center".equals(at.align) ? 36 : 0, from = "right".equals(at.align) ? at.x - 72 : at.x - half;
        line(from + 2, at.y + 42, from + 2 + 68 * alpha, at.y + 42, 4, Math.round(255 * alpha) << 24 | at.accent & 0xFFFFFF);
    }

    void clock(Scene.Words at, String[] words) {
        float px = 240 * DP;
        Font big = font(thin, px, -.03f);
        boolean two = at.lines == 2;
        float need = g.getFontMetrics(big).stringWidth(two ? "88" : "88:88");
        if (need > at.wide) big = font(thin, px *= at.wide / need, -.03f);
        Font day = font(light, 23 * DP, 0), small = font(regular, 17 * DP, 0);
        FontMetrics b = g.getFontMetrics(big), d = g.getFontMetrics(day), s = g.getFontMetrics(small);
        float bh = px * (two ? 1.17f * 1.86f : 1.17f), dh = 23 * DP * 1.17f, sh = 17 * DP * 1.17f, icon = 26 * DP;
        float all = bh + 6 * DP + dh + 7 * DP + sh + 20 * DP + icon + 6 * DP + sh, y = at.y - all / 2;
        if (two) {
            write(big, words[0].substring(0, 2), at.x, y + px * .93f, at.align, at.ink);
            write(big, words[0].substring(3), at.x, y + px * (.93f + 1.17f * .86f), at.align, at.ink);
        } else write(big, words[0], at.x, y + px * .93f, at.align, at.ink);
        y += bh + 6 * DP;
        write(day, words[1], at.x, y + 23 * DP * .93f, at.align, at.ink);
        y += dh + 7 * DP;
        write(small, words[2], at.x, y + 17 * DP * .93f, at.align, at.accent);
        y += sh + 20 * DP;
        write(small, words[4], at.x, y + icon + 6 * DP + 17 * DP * .93f, at.align, at.dim);
        float w = s.stringWidth(words[3]) + icon + 9 * DP, x = "left".equals(at.align) ? at.x : "right".equals(at.align) ? at.x - w : at.x - w / 2;
        BufferedImage tint = new BufferedImage(sky.getWidth(), sky.getHeight(), BufferedImage.TYPE_INT_ARGB);
        for (int j = 0; j < tint.getHeight(); j++) for (int i = 0; i < tint.getWidth(); i++) tint.setRGB(i, j, sky.getRGB(i, j) & 0xFF000000 | at.accent & 0xFFFFFF);
        g.drawImage(tint, Math.round(x), Math.round(y), Math.round(icon), Math.round(icon), null);
        write(small, words[3], x + icon + 9 * DP, y + icon / 2 + 17 * DP * .36f, "left", at.dim);
    }

    public static void main(String[] a) throws Exception {
        String fonts = System.getenv("CHU");
        thin = Font.createFont(Font.TRUETYPE_FONT, new File(fonts, "lumio-thin.ttf"));
        light = Font.createFont(Font.TRUETYPE_FONT, new File(fonts, "lumio-light.ttf"));
        regular = Font.createFont(Font.TRUETYPE_FONT, new File(fonts, "lumio-regular.ttf"));
        sky = ImageIO.read(new File(System.getenv("TROI")));
        String[] words = System.getenv().getOrDefault("GIO", "09:41|Thứ Sáu, 01/01/2027|Âm lịch 24/11 năm Bính Ngọ|29°  ·  Có mây|Trong nhà 26,5°, 58%").split("\\|");
        Ve pen = new Ve();
        Scene scene = ScenePack.open(new File(a[0]));
        for (String file : scene.files()) {
            BufferedImage read = ImageIO.read(new File(a[1], file.replaceAll("\\..*", ".png")));
            BufferedImage one = new BufferedImage(read.getWidth(), read.getHeight(), BufferedImage.TYPE_INT_ARGB_PRE);
            one.getGraphics().drawImage(read, 0, 0, null);
            pen.pictures.put(file, one);
        }
        pen.title = "-".equals(a[2]) ? "" : a[2];
        long from = Long.parseLong(a[3]), to = Long.parseLong(a[4]), step = Long.parseLong(a[5]);
        BufferedImage frame = new BufferedImage(Scene.WIDE, Scene.HIGH, BufferedImage.TYPE_3BYTE_BGR);
        OutputStream out = "-".equals(a[6]) ? new BufferedOutputStream(new FileOutputStream(FileDescriptor.out), 1 << 20) : null;
        for (long at = from; at <= to; at += step) {
            Graphics2D g = pen.g = frame.createGraphics();
            g.setRenderingHint(RenderingHints.KEY_ANTIALIASING, RenderingHints.VALUE_ANTIALIAS_ON);
            g.setRenderingHint(RenderingHints.KEY_TEXT_ANTIALIASING, RenderingHints.VALUE_TEXT_ANTIALIAS_ON);
            g.setRenderingHint(RenderingHints.KEY_FRACTIONALMETRICS, RenderingHints.VALUE_FRACTIONALMETRICS_ON);
            g.setRenderingHint(RenderingHints.KEY_INTERPOLATION, RenderingHints.VALUE_INTERPOLATION_BILINEAR);
            g.setRenderingHint(RenderingHints.KEY_STROKE_CONTROL, RenderingHints.VALUE_STROKE_PURE);
            g.setColor(Color.BLACK);
            g.fillRect(0, 0, Scene.WIDE, Scene.HIGH);
            scene.draw(pen, at, false);
            if (scene.clock != null) pen.clock(scene.clock, words);
            float shown = scene.shown(at);
            if (shown < 1) { g.setColor(new Color(0, 0, 0, 1 - shown)); g.fillRect(0, 0, Scene.WIDE, Scene.HIGH); }
            g.dispose();
            if (out == null) ImageIO.write(frame, "png", new File(from == to ? a[6] : a[6].replace(".png", "-" + at + ".png")));
            else out.write(((DataBufferByte) frame.getRaster().getDataBuffer()).getData());
        }
        if (out != null) out.flush();
    }
}
